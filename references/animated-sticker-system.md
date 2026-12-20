# 原生手绘 2D 动图与微信动态表情包系统 (`animated-sticker-system.md`)

> **核心避坑铁律（血泪实战总结）**：
> 1. **禁止用 9 层粗颗粒度剪纸平移动画做正式动图**：缺少「肩 → 上臂 → 前臂」骨骼链与网格变形时，抬手会出现「凭空长手、肩膀不动、表情生硬闪切」的廉价穿帮感。
> 2. **首尾帧必须使用「带完整袖口、袖扣与手势」的定版图**：绝不用只裁到胸口的 1:1 头像去驱动挥手视频（模型会临场瞎编卷边袖口并裁掉头顶）；必须用完整全身/半身定妆母版（如 `assets/leo-pose-wave.jpg`、`leo-pose-viewfinder.jpg`、`leo-pose-rec.jpg`、`leo-wardrobe-w2-cafe.jpg`），并把**同一张定版图同时放进首帧（Start Frame）和尾帧（End Frame）**，实现 **100% 无缝循环、袖口纽扣零漂移**！
> 3. **微信动态表情必须透明底 + 白边 + ≤ 500 KB**：使用内置脚本 `scripts/build_wechat_dynamic_gif.py` 逐帧泛洪抠除暖白底、加 2–3px 深色模式白色外描边、压至 `240×240` 且 `≤ 500 KB`，同时自动生成 `120×120` 透明底缩略图 PNG。

---

## 一、Google Flow 首尾帧 2D 动图标准参数

- **模式**：`Video (视频)` → `Frames (帧 / 首尾帧)`
- **模型**：`Veo 3.1 - Lite`（性价比最高，10 credits/条）或 `Omni Flash`
- **画幅**：`9:16`（竖屏完整容纳 3:4 全身像，头顶与鞋底留白充足，绝不裁头）
- **首帧 & 尾帧**：**同时挂载同一张带完整袖口的定版全身/半身图**（保证无缝循环）

### 标准英文 Motion Prompt 模板

```text
Smooth, charming Japanese studio-grade 2D hand-drawn colored-pencil animation of this exact character [NAME] on a completely static, clean warm ivory paper background (#FFFDF7). Locked static camera, zero zoom or pan. Keeping his/her exact jacket sleeve cuffs, buttons, double stitching, signature chest badge, pants, and footwear 100% intact and consistent, [NAME] performs [SUBTLE_NATURAL_MOTION, e.g. "gently waves his already-raised right hand side-to-side with natural wrist and shoulder motion" / "nods cheerfully while gently shifting his director viewfinder hands" / "presses the glowing coral-red REC button with a playful bounce" / "lifts the takeaway coffee cup slightly with a cozy closed-eye smile"], blinks softly once, as a light breeze subtly sways his hair tufts, and smoothly returns to the exact starting pose. Preserve 100% of the Deep Pine-Teal (#0F5257) hand-drawn colored-pencil outlines and rich wax-crayon texture. Zero morphing, zero cuff distortion, pure authentic 2D hand-drawn animation.
```

---

## 二、一键编译微信动态表情包（透明底 GIF ≤ 500 KB）

微信表情开放平台（`sticker.weixin.qq.com`）动态表情专辑硬指标：
- **数量**：8 张 / 16 张 / 24 张
- **主图**：`240 × 240 px` 透明底 GIF，单张 **`≤ 500 KB`**（带 2–3px 白色外描边防深色模式糊掉）
- **缩略图**：`120 × 120 px` 透明底 PNG，单张 **`≤ 50 KB`**

运行内置脚本一键转换任意 Flow MP4：

```bash
python3 scripts/build_wechat_dynamic_gif.py \
  --input ./Leo_waving.mp4 \
  --out ./01.gif \
  --thumb ./thumb_01.png \
  --crop bust \
  --caption "嗨呀！"
```
