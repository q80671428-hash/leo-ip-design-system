#!/usr/bin/env python3
"""
Convert a Google Flow (Veo / Omni) hand-drawn 2D character MP4 (on solid ivory/white bg)
into a 100% compliant WeChat Dynamic Sticker:
- 240x240 transparent-background GIF <= 500 KB with crisp white Dark-Mode rim
- Optional bold hand-style Chinese caption (with white stroke for Dark Mode)
- Matching 120x120 transparent PNG thumbnail <= 50 KB
"""
import argparse
import os
import subprocess
import tempfile
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont


def flood_remove_bg_rgba(im_rgb: Image.Image, dist_thresh: float = 34.0) -> Image.Image:
    arr = np.array(im_rgb.convert("RGB"), dtype=np.float32)
    h, w, _ = arr.shape
    corners = np.array([arr[8, 8], arr[8, w - 9], arr[16, 16], arr[16, w - 17]], dtype=np.float32)
    bg = np.median(corners, axis=0)
    dist = np.linalg.norm(arr - bg, axis=2)
    cand = dist <= dist_thresh

    vis = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        for y in (0, 1, 2, h - 1, h - 2):
            if cand[y, x] and not vis[y, x]: vis[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, 1, 2, w - 1, w - 2):
            if cand[y, x] and not vis[y, x]: vis[y, x] = True; q.append((y, x))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not vis[ny, nx] and cand[ny, nx]:
                vis[ny, nx] = True
                q.append((ny, nx))

    alpha = np.where(vis, 0, 255).astype(np.uint8)
    # Zero out 3px outer video-border frame so MP4 edge pixels never create vertical lines
    alpha[:3, :] = 0
    alpha[:, :3] = 0
    alpha[:, -3:] = 0
    # Keep all meaningful foreground components (character + props like REC button), dropping tiny dust specks (< 120px)
    m = alpha > 128
    c_vis = np.zeros((h, w), dtype=bool)
    keep_pts = []
    for y in range(h):
        for x in range(w):
            if m[y, x] and not c_vis[y, x]:
                cq = deque([(y, x)]); c_vis[y, x] = True; pts = []
                while cq:
                    cy, cx = cq.popleft(); pts.append((cy, cx))
                    for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                        if 0 <= ny < h and 0 <= nx < w and m[ny, nx] and not c_vis[ny, nx]:
                            c_vis[ny, nx] = True; cq.append((ny, nx))
                if len(pts) >= 120:
                    keep_pts.extend(pts)
    alpha[:, :] = 0
    for py, px in keep_pts:
        alpha[py, px] = 255
    # Close open bottom tee/torso gap strictly inside character silhouette
    for y in range(int(h * 0.65), h):
        xs = np.where(alpha[y] > 128)[0]
        if len(xs) >= 2 and (xs[-1] - xs[0]) > int(w * 0.16):
            alpha[y, xs[0]:xs[-1] + 1] = 255

    rgba = im_rgb.convert("RGBA")
    rgba.putalpha(Image.fromarray(alpha, mode="L"))
    return rgba


def add_white_rim(rgba: Image.Image, radius: int = 3) -> Image.Image:
    alpha = rgba.split()[3]
    expanded = alpha.filter(ImageFilter.MaxFilter(radius * 2 + 1))
    rim = Image.new("RGBA", rgba.size, (255, 255, 255, 0))
    rim.putalpha(expanded)
    return Image.alpha_composite(rim, rgba)


def draw_caption(rgba: Image.Image, text: str, color=(15, 82, 87, 255)) -> Image.Image:
    if not text:
        return rgba
    draw = ImageDraw.Draw(rgba)
    font_paths = [
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
    ]
    font = None
    for fp in font_paths:
        if os.path.exists(fp):
            font = ImageFont.truetype(fp, 34)
            break
    if font is None:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=5)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (rgba.width - tw) // 2
    y = rgba.height - th - 12
    draw.text((x, y), text, font=font, fill=color, stroke_width=5, stroke_fill=(255, 255, 255, 255))
    return rgba


def quantize_transparent_gif_frame(rgba: Image.Image, colors: int = 96) -> Image.Image:
    """Convert RGBA frame to palette-mode P with explicit single transparent index 255."""
    alpha = np.array(rgba.split()[3])
    mask_trans = alpha < 128
    # Composite onto white for clean RGB quantization of opaque pixels
    rgb = Image.new("RGB", rgba.size, (255, 255, 255))
    rgb.paste(rgba, mask=rgba.split()[3])
    q = rgb.quantize(colors=colors, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
    q_arr = np.array(q)
    # Reserve index 255 for transparency
    pal = q.getpalette()
    if len(pal) < 768:
        pal = pal + [0] * (768 - len(pal))
    q_arr = np.where(mask_trans, 255, np.minimum(q_arr, colors - 1)).astype(np.uint8)
    out = Image.fromarray(q_arr, mode="P")
    out.putpalette(pal)
    out.info["transparency"] = 255
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input Flow MP4 path")
    parser.add_argument("--out", required=True, help="Output 240x240 transparent GIF path")
    parser.add_argument("--thumb", help="Optional 120x120 transparent PNG thumbnail path")
    parser.add_argument("--crop", choices=["bust", "full"], default="bust")
    parser.add_argument("--caption", default="", help="Optional short Chinese caption (<= 4 chars)")
    parser.add_argument("--caption-color", default="teal", choices=["teal", "coral"])
    parser.add_argument("--duration", type=float, default=3.2, help="Loop clip duration in seconds")
    parser.add_argument("--fps", type=int, default=10)
    args = parser.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    color = (249, 65, 68, 255) if args.caption_color == "coral" else (15, 82, 87, 255)

    with tempfile.TemporaryDirectory() as tmp:
        # Extract frames via ffmpeg
        if args.crop == "bust":
            # For 720x1280 9:16 full-body vertical video, top 720x720 from y=20 captures full head + waving hand + chore jacket
            vf = f"fps={args.fps},crop=720:720:0:20,scale=240:240:flags=lanczos"
        else:
            vf = f"fps={args.fps},scale=240:240:force_original_aspect_ratio=decrease:flags=lanczos,pad=240:240:(ow-iw)/2:(oh-ih)/2:#FFFDF7"

        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", args.input, "-t", str(args.duration), "-vf", vf, f"{tmp}/f_%03d.png"],
            check=True,
        )
        frame_files = sorted(f for f in os.listdir(tmp) if f.endswith(".png"))
        rgba_frames = []
        for fn in frame_files:
            im = Image.open(os.path.join(tmp, fn)).convert("RGB")
            cut = flood_remove_bg_rgba(im, dist_thresh=34.0)
            cut = add_white_rim(cut, radius=2)
            cut = draw_caption(cut, args.caption, color=color)
            rgba_frames.append(cut)

        # Save 120x120 transparent PNG thumbnail from mid frame
        if args.thumb:
            os.makedirs(os.path.dirname(os.path.abspath(args.thumb)), exist_ok=True)
            mid = rgba_frames[len(rgba_frames) // 2].resize((120, 120), Image.LANCZOS)
            mid.save(args.thumb, format="PNG", optimize=True)

        # Save RGBA frames to tmp/rgba_%03d.png and let ffmpeg encode true transparent animated GIF!
        for i, rf in enumerate(rgba_frames):
            rf.save(f"{tmp}/rgba_{i:03d}.png")

        limit = 500 * 1024
        for out_fps, colors in [(args.fps, 96), (args.fps, 64), (max(6, args.fps - 2), 64), (max(6, args.fps - 3), 48)]:
            pal = f"{tmp}/pal.png"
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-framerate", str(args.fps), "-i", f"{tmp}/rgba_%03d.png",
                 "-vf", f"fps={out_fps},palettegen=max_colors={colors}:reserve_transparent=1:stats_mode=diff", pal],
                check=True,
            )
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-framerate", str(args.fps), "-i", f"{tmp}/rgba_%03d.png", "-i", pal,
                 "-lavfi", f"fps={out_fps}[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle:alpha_threshold=128", args.out],
                check=True,
            )
            sz = os.path.getsize(args.out)
            if sz <= limit:
                print(f"OK: {args.out} -> {sz} bytes ({out_fps}fps, {colors} colors, TRUE TRANSPARENT)")
                return
        print(f"WARN: {args.out} -> {os.path.getsize(args.out)} bytes (exceeds 500KB)")


if __name__ == "__main__":
    main()
