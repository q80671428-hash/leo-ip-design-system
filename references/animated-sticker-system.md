# 原生手绘 2D 动图与微信动态表情包系统 (`animated-sticker-system.md`)

> **核心避坑铁律（血泪实战总结）**：
> 1. **禁止用 9 层粗颗粒度剪纸平移动画做正式动图**：缺少「肩 → 上臂 → 前臂」骨骼链与网格变形时，抬手会出现「凭空长手、肩膀不动、表情生硬闪切」的廉价穿帮感。
> 2. **首尾帧必须使用「带完整袖口、袖扣与手势」的定版图**：绝不用只裁到胸口的 1:1 头像去驱动挥手视频（模型会临场瞎编卷边袖口并裁掉头顶）；必须用完整全身/半身定妆母版（如 `assets/leo-pose-wave.jpg`、`leo-pose-viewfinder.jpg`、`leo-pose-rec.jpg`、`leo-wardrobe-w2-cafe.jpg`），并把**同一张定版图同时放进首帧（Start Frame）和尾帧（End Frame）**，实现 **100% 无缝循环、袖口纽扣零漂移**！
> 3. **微信动态表情必须透明底 + 白边 + ≤ 500 KB**：使用内置脚本 `scripts/build_wechat_dynamic_gif.py` 逐帧泛洪抠除暖白底、3 帧时序稳定去闪烁、保留高速挥手/出拳与细小标点（如 `?` 下方的点）、加 2–3px 深色模式白色外描边、压至 `240×240` 且 `≤ 500 KB`，同时自动生成 `120×120` 透明底缩略图 PNG。
> 4. **静态感动作必须显式放大动效幅度（防“伪静态图”）**：像「晚安啦」「思考」「等待」这类偏安静的表情，如果 Prompt 只写轻微眨眼或微呼吸，Veo 容易生成肉眼几乎静止的画面。必须在 Prompt 中显式加入**清晰可见的周期性动作**（例如：身体/肩膀明显上下呼吸起伏、头轻轻点下再抬起、彩色手绘 `Zzz` / 气泡 / 星光持续向上飘动并缩放），确保在 `240×240` 小尺寸下也有一眼可辨的动感。

---

## 一、Google Flow 首尾帧 2D 动图标准参数

- **模式**：`Video (视频)` → `Frames (帧 / 首尾帧)`
- **模型**：`Veo 3.1 - Lite`（性价比最高，10 credits/条）或 `Omni Flash`
- **画幅**：`9:16`（竖屏完整容纳 3:4 全身像，头顶与鞋底留白充足，绝不裁头；导出为微信 `240×240` 1:1 表情时，通过 `build_wechat_dynamic_gif.py` 的 `--crop bust` 或 `--crop square` 自动居中裁切为正方形，无拉伸变形）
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

---

## 三、动态表情专辑提审配套物料清单（缺一不可）

在微信表情开放平台（`sticker.weixin.qq.com`）提交动态表情专辑时，除 16 张主图 GIF 与 16 张缩略图 PNG 外，还需准备以下 **5 张独立配套物料**（不要直接复用静态专辑的旧图，保持当季动态主题统一）：

| 物料名称 | 尺寸 | 格式 | 大小限制 | 视觉规范 |
| :--- | :--- | :--- | :--- | :--- |
| **表情详情页横幅 (Banner)** | `750 × 400 px` | JPG / PNG | `≤ 500 KB` | 暖白/柔和渐变底 + IP 动态主视觉 + **清晰醒目的 IP 英文/中文名字字样（如 `Leo`）** |
| **表情封面 (Cover)** | `240 × 240 px` | PNG（透明底） | `≤ 500 KB` | 带 2–3px 白色外描边，人物面部居中偏大、具代表性 |
| **聊天页图标 (Icon)** | `50 × 50 px` | PNG（透明底） | `≤ 100 KB` | 头部特写为主（去掉琐碎道具），小尺寸一眼认出 IP |
| **赞赏引导图 (Praise Guide)** | `750 × 560 px` | JPG / PNG | `≤ 500 KB` | 搭配简短真诚的赞赏引导语（如「喜欢这套动图的话，请 Leo 喝杯咖啡吧」），人物比心/端咖啡/鞠躬姿势 |
| **赞赏致谢图 (Praise Thanks)** | `750 × 750 px` | JPG / PNG | `≤ 500 KB` | 开心比耶/抱拳致谢姿势 + 温暖感谢文案 |
