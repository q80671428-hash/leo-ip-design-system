#!/usr/bin/env python3
"""
Compile a 100% compliant WeChat Sticker Open Platform (sticker.weixin.qq.com)
16-sticker static album submission bundle from 4x (2x2) sticker sheets + avatar + banner.
"""
import argparse
import json
import os
from collections import deque
import numpy as np
from PIL import Image, ImageFilter


def flood_remove_outer_bg(im_rgb: Image.Image, dist_thresh: float = 28.0, feather: bool = True) -> Image.Image:
    """Remove ONLY the exterior background matching corner colors via 4-connected BFS,
    preserving interior whites (eyes, tee, teeth, die-cut white rim)."""
    arr = np.array(im_rgb.convert("RGB"), dtype=np.float32)
    h, w, _ = arr.shape
    # Sample 4 corners to get the true paper/background color (handles pure white AND warm ivory paper!)
    corners = np.array([arr[0, 0], arr[0, w - 1], arr[h - 1, 0], arr[h - 1, w - 1]], dtype=np.float32)
    bg_color = np.median(corners, axis=0)
    dist = np.linalg.norm(arr - bg_color, axis=2)
    is_bg_cand = dist <= dist_thresh

    visited = np.zeros((h, w), dtype=bool)
    q = deque()

    for x in range(w):
        if is_bg_cand[0, x]:
            visited[0, x] = True
            q.append((0, x))
        if is_bg_cand[h - 1, x] and not visited[h - 1, x]:
            visited[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if is_bg_cand[y, 0] and not visited[y, 0]:
            visited[y, 0] = True
            q.append((y, 0))
        if is_bg_cand[y, w - 1] and not visited[y, w - 1]:
            visited[y, w - 1] = True
            q.append((y, w - 1))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_bg_cand[ny, nx]:
                visited[ny, nx] = True
                q.append((ny, nx))

    alpha = np.where(visited, 0, 255).astype(np.uint8)
    alpha_im = Image.fromarray(alpha, mode="L")
    if feather:
        alpha_im = alpha_im.filter(ImageFilter.GaussianBlur(radius=0.6))
    rgba = im_rgb.convert("RGBA")
    rgba.putalpha(alpha_im)
    return rgba


def remove_border_slivers(rgba: Image.Image, strip_px: int = 12) -> Image.Image:
    """Drop tiny disconnected slivers touching the top/bottom/left/right cut seam of a 2x2 tile."""
    arr = np.array(rgba)
    alpha = arr[:, :, 3] > 30
    h, w = alpha.shape
    visited = np.zeros((h, w), dtype=bool)
    keep = np.zeros((h, w), dtype=bool)
    comps = []

    for y in range(h):
        for x in range(w):
            if alpha[y, x] and not visited[y, x]:
                q = deque([(y, x)])
                visited[y, x] = True
                pts = []
                touches_seam = False
                while q:
                    cy, cx = q.popleft()
                    pts.append((cy, cx))
                    if cy < 3 or cy >= h - 3 or cx < 3 or cx >= w - 3:
                        touches_seam = True
                    for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                        if 0 <= ny < h and 0 <= nx < w and alpha[ny, nx] and not visited[ny, nx]:
                            visited[ny, nx] = True
                            q.append((ny, nx))
                comps.append((len(pts), touches_seam, pts))

    if not comps:
        return rgba
    max_area = max(c[0] for c in comps)
    for area, touches_seam, pts in comps:
        # Drop any tiny sliver touching the crop seam (from neighbor tile's drop shadow/rim)
        if touches_seam and area < max_area * 0.08:
            continue
        if area < 25:
            continue
        for py, px in pts:
            keep[py, px] = True

    arr[:, :, 3] = np.where(keep, arr[:, :, 3], 0)
    return Image.fromarray(arr, mode="RGBA")


def find_clean_split(sheet_rgb: Image.Image):
    """Find the whitest horizontal & vertical gutter near the center of a 2x2 sheet."""
    arr = np.array(sheet_rgb, dtype=np.float32)
    h, w, _ = arr.shape
    whiteness = arr.mean(axis=2)  # 255 = pure white
    y0, y1 = int(h * 0.44), int(h * 0.56)
    x0, x1 = int(w * 0.44), int(w * 0.56)
    row_scores = whiteness[y0:y1, :].mean(axis=1)
    col_scores = whiteness[:, x0:x1].mean(axis=0)
    mh = y0 + int(np.argmax(row_scores))
    mw = x0 + int(np.argmax(col_scores))
    return mw, mh


def add_white_outline(rgba: Image.Image, radius: int = 3) -> Image.Image:
    """Add a clean white sticker rim around the opaque alpha mask for WeChat Dark Mode."""
    alpha = rgba.split()[3]
    expanded = alpha.filter(ImageFilter.MaxFilter(radius * 2 + 1))
    expanded = expanded.filter(ImageFilter.GaussianBlur(radius=0.5))
    rim = Image.new("RGBA", rgba.size, (255, 255, 255, 0))
    rim.putalpha(expanded)
    return Image.alpha_composite(rim, rgba)


def fit_to_square(rgba: Image.Image, size: int, margin: int) -> Image.Image:
    """Crop to non-transparent bbox and center cleanly inside size x size with safe margin."""
    alpha = np.array(rgba.split()[3])
    ys, xs = np.where(alpha > 20)
    if len(xs) == 0 or len(ys) == 0:
        return rgba.resize((size, size), Image.LANCZOS)
    cropped = rgba.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
    cw, ch = cropped.size
    target = size - margin * 2
    scale = min(target / cw, target / ch)
    nw, nh = max(1, int(round(cw * scale))), max(1, int(round(ch * scale)))
    resized = cropped.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(resized, ((size - nw) // 2, (size - nh) // 2), resized)
    return canvas


def save_png_under_limit(im: Image.Image, path: str, max_bytes: int):
    im.save(path, format="PNG", optimize=True)
    if os.path.getsize(path) <= max_bytes:
        return
    for colors in (256, 192, 128, 96, 64):
        q = im.quantize(colors=colors, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
        q.save(path, format="PNG", optimize=True)
        if os.path.getsize(path) <= max_bytes:
            return


def save_jpg_under_limit(im: Image.Image, path: str, max_bytes: int):
    rgb = im.convert("RGB")
    for q in (90, 84, 78, 72, 66, 60, 54):
        rgb.save(path, format="JPEG", quality=q, optimize=True, progressive=True)
        if os.path.getsize(path) <= max_bytes:
            return


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sheets", nargs=4, required=True, help="4x 2x2 sticker sheet images (16 stickers)")
    parser.add_argument("--avatar", required=True, help="1:1 bust avatar for cover (240x240) and icon (50x50)")
    parser.add_argument("--banner", required=True, help="16:9 text-free colorful banner image")
    parser.add_argument("--out", required=True, help="Output submission folder")
    args = parser.parse_args()

    d_main = os.path.join(args.out, "01_main_240x240")
    d_thumb = os.path.join(args.out, "02_thumb_120x120")
    d_cover = os.path.join(args.out, "03_cover_240x240")
    d_icon = os.path.join(args.out, "04_icon_50x50")
    d_banner = os.path.join(args.out, "05_banner_750x400")
    for d in (d_main, d_thumb, d_cover, d_icon, d_banner):
        os.makedirs(d, exist_ok=True)

    audit = {"stickers": [], "assets": [], "all_passed": True}
    main_imgs = []
    idx = 1

    # 1. Slice 4 sheets -> 16 transparent 240x240 main stickers + 120x120 thumbnails
    for sheet_path in args.sheets:
        sheet = Image.open(sheet_path).convert("RGB")
        w, h = sheet.size
        mw, mh = find_clean_split(sheet)
        boxes = [(0, 0, mw, mh), (mw, 0, w, mh), (0, mh, mw, h), (mw, mh, w, h)]
        for box in boxes:
            tile = sheet.crop(box)
            cutout = flood_remove_outer_bg(tile, dist_thresh=30.0, feather=True)
            cutout = remove_border_slivers(cutout)
            cutout = add_white_outline(cutout, radius=3)
            main_im = fit_to_square(cutout, 240, margin=8)
            thumb_im = fit_to_square(cutout, 120, margin=4)

            p_main = os.path.join(d_main, f"{idx:02d}.png")
            p_thumb = os.path.join(d_thumb, f"{idx:02d}.png")
            save_png_under_limit(main_im, p_main, 500 * 1024)
            save_png_under_limit(thumb_im, p_thumb, 50 * 1024)

            sz_main = os.path.getsize(p_main)
            sz_thumb = os.path.getsize(p_thumb)
            trans_pct = float((np.array(main_im.split()[3]) < 10).mean() * 100)
            ok = sz_main <= 500 * 1024 and sz_thumb <= 50 * 1024 and trans_pct >= 12.0
            if not ok:
                audit["all_passed"] = False
            audit["stickers"].append({
                "id": f"{idx:02d}",
                "main_bytes": sz_main,
                "thumb_bytes": sz_thumb,
                "transparent_pct": round(trans_pct, 1),
                "ok": ok,
            })
            main_imgs.append(main_im)
            idx += 1

    # 2. Cover (240x240 transparent PNG <= 80KB, no text) & Icon (50x50 head-only transparent PNG <= 30KB)
    av_rgb = Image.open(args.avatar).convert("RGB")
    aw, ah = av_rgb.size
    # Close the open bottom edge of the inner white tee so BFS flood-fill doesn't enter the shirt from below
    av_arr = np.array(av_rgb)
    # Find the lowest non-background row of the jacket/bust
    corners_av = np.array([av_arr[0, 0], av_arr[0, aw - 1]], dtype=np.float32)
    bg_av = np.median(corners_av, axis=0)
    non_bg_mask = np.linalg.norm(av_arr.astype(np.float32) - bg_av, axis=2) > 30.0
    # For each row inside the bust (y > 60% height), mark pixels strictly between left & right jacket edges as interior (opaque)
    av_cut = flood_remove_outer_bg(av_rgb, dist_thresh=30.0, feather=False)
    av_rgba = np.array(av_cut)
    for y in range(int(ah * 0.58), ah):
        xs = np.where(av_rgba[y, :, 3] > 128)[0]
        if len(xs) >= 2 and (xs[-1] - xs[0]) > int(aw * 0.15):
            av_rgba[y, xs[0]:xs[-1] + 1, 3] = 255
    av_cut = Image.fromarray(av_rgba, mode="RGBA")
    av_cut = add_white_outline(av_cut, radius=5)
    cover_im = fit_to_square(av_cut, 240, margin=8)
    p_cover = os.path.join(d_cover, "cover_240x240.png")
    save_png_under_limit(cover_im, p_cover, 80 * 1024)

    # Head-only crop (top 60% of avatar) for crisp 50x50 chat bar icon
    head_rgb = av_rgb.crop((int(aw * 0.14), int(ah * 0.04), int(aw * 0.86), int(ah * 0.62)))
    head_cut = flood_remove_outer_bg(head_rgb, dist_thresh=30.0, feather=False)
    h_rgba = np.array(head_cut)
    hh, hw = h_rgba.shape[:2]
    for y in range(int(hh * 0.72), hh):
        xs = np.where(h_rgba[y, :, 3] > 128)[0]
        if len(xs) >= 2:
            h_rgba[y, xs[0]:xs[-1] + 1, 3] = 255
    head_cut = Image.fromarray(h_rgba, mode="RGBA")
    head_cut = add_white_outline(head_cut, radius=6)
    icon_im = fit_to_square(head_cut, 50, margin=2)
    p_icon = os.path.join(d_icon, "icon_50x50.png")
    save_png_under_limit(icon_im, p_icon, 30 * 1024)

    # 3. Detail Banner (750x400 non-transparent JPEG <= 80KB, zero text, colorful background)
    ban = Image.open(args.banner).convert("RGB")
    bw, bh = ban.size
    target_ratio = 750 / 400
    cur_ratio = bw / bh
    if cur_ratio > target_ratio:
        nw = int(round(bh * target_ratio))
        left = (bw - nw) // 2
        ban_crop = ban.crop((left, 0, left + nw, bh))
    else:
        nh = int(round(bw / target_ratio))
        top = (bh - nh) // 2
        ban_crop = ban.crop((0, top, bw, top + nh))
    ban_final = ban_crop.resize((750, 400), Image.LANCZOS)
    p_banner = os.path.join(d_banner, "banner_750x400.jpg")
    save_jpg_under_limit(ban_final, p_banner, 80 * 1024)

    for name, path, limit in [
        ("cover_240x240.png", p_cover, 80 * 1024),
        ("icon_50x50.png", p_icon, 30 * 1024),
        ("banner_750x400.jpg", p_banner, 80 * 1024),
    ]:
        sz = os.path.getsize(path)
        im_chk = Image.open(path)
        trans = float((np.array(im_chk.split()[3]) < 10).mean() * 100) if im_chk.mode == "RGBA" else 0.0
        ok = sz <= limit and (im_chk.mode != "RGBA" or trans >= 15.0)
        if not ok:
            audit["all_passed"] = False
        audit["assets"].append({"name": name, "bytes": sz, "limit": limit, "transparent_pct": round(trans, 1), "ok": ok})

    # 4. Build Dark-Mode Contact Sheet (WeChat Dark Mode #191919) for visual QA (16 stickers + cover + icon)
    sheet_w, sheet_h = 4 * 260 + 20, 4 * 260 + 20
    dark_sheet = Image.new("RGBA", (sheet_w, sheet_h), (25, 25, 25, 255))
    for i, sim in enumerate(main_imgs):
        r, c = divmod(i, 4)
        dark_sheet.paste(sim, (20 + c * 260, 20 + r * 260), sim)
    dark_sheet.convert("RGB").save(os.path.join(args.out, "preview_dark_mode_16.png"))

    # Also build Cover + Icon Dark-Mode preview
    ci = Image.new("RGBA", (380, 280), (25, 25, 25, 255))
    ci.paste(cover_im, (20, 20), cover_im)
    ci.paste(icon_im, (295, 115), icon_im)
    ci.convert("RGB").save(os.path.join(args.out, "preview_cover_icon_dark.png"))

    with open(os.path.join(args.out, "spec_audit.json"), "w", encoding="utf-8") as f:
        json.dump(audit, f, ensure_ascii=False, indent=2)

    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
