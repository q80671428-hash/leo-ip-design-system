# 个人 IP 表情包与贴纸系统 (`sticker-pack-system.md`)

> **核心铁律：发到微信群里缩小到 100px 依然一眼认出「这就是你」**
> 1. **身份不可丢**：表情包绝不能画成通用光头/无特征圆脸，必须保留**标志性发型 + 招牌外套领口与胸口 `• REC` 徽章 + 深墨青 `#0F5257` 彩色手绘描边 + 彩铅蜡笔质感**；
> 2. **情绪必须放大 2 倍**：相比头像的温和微笑，表情包要大胆放大眉眼弧度、手势动作和漫画符号（汗滴、星星眼、小火花、问号、叹号），一眼传递情绪；
> 3. **严禁 16 宫格一锅炖**：单图塞太多表情必导致五官崩坏、中文字糊成乱码。只允许以下两种高良率模式：
>    - **模式 S1（单张 1:1 精品表情，最推荐）**：1 张图只画 1 个大头/胸像夸张表情 + 1 个超短中文手写梗词（≤ 4 字），成片率最高、可直接导入微信表情；
>    - **模式 S2（2×2 四连精品卡）**：单张 1:1 最多只放 4 个独立情绪（四象限大方留白，互不重叠），生成后用下方脚本一键无损切出 4 张独立 PNG。

---

## 一、个人创作者高频 12 枚表情包词库（直接点单生成）

| 分组 | 编号 | 情绪动作 | 极简中文手写梗字（≤ 4 字） | 适用场景 |
| :--- | :--- | :--- | :--- | :--- |
| **日常互动** | `E01` | 灿烂大笑竖大拇指 + 小星星 | `稳了！` | 搞定需求 / 夸人 |
| | `E02` | 双手合十微笑鞠躬 + 暖腮红 | `收到！` | 微信群秒回 |
| | `E03` | 歪头比心 / 挥手打招呼 | `嗨呀` | 公众号开头 / 加好友 |
| | `E04` | 双眼放光星星眼 + 捧脸 | `太香了` | 安利好工具 / 惊喜 |
| **职场 / 创作梗** | `E05` | 托腮皱眉头顶冒小问号 | `啥情况？` | 疑惑 / 排查问题 |
| | `E06` | 满头小汗滴双手举白旗/投降 | `已老实` | 幽默认错 / 踩坑 |
| | `E07` | 戴耳机猛敲键盘燃起小火苗 | `爆肝中` | 熬夜写稿 / 赶版本 |
| | `E08` | 双手比导演取景框自信眨眼 | `安排！` | 接单 / 开始干活 |
| **产品专属梗** | `E09` | 兴奋按下红色大 REC 键 | `等我录屏` | 微信群发教程前预告 |
| | `E10` | 拿着放大镜凑近看屏幕 | `细节拉满` | 夸细节 / 炫产品画质 |
| | `E11` | 舒服端起咖啡杯眯眼微笑 | `摸会鱼` | 轻松收尾 / 周末互动 |
| | `E12` | 双手挥舞小彩带欢呼庆祝 | `上线啦！` | 发新版本 / 破万赞庆祝 |

---

## 二、标准表情包英文 Prompt 模板

### 模式 S1：单张 1:1 精品微信表情包（最稳、零变形）

**使用方式**：挂载定版头像（如 `assets/leo-avatar-b1.jpg`）作为唯一参考图，Aspect Ratio `1:1`。

```text
Expressive 1:1 die-cut style hand-drawn colored-pencil and soft wax-crayon creator sticker of the EXACT same character [NAME] from the reference image:
- IDENTITY LOCK: Keep the exact same tousled dark hair with white pencil highlights, deep pine-teal (#0F5257) hand-drawn colored-pencil outlines, rich wax-crayon shading texture, and signature vibrant Tangerine-Orange (#FF5E1A) chore jacket collar with deep pine-teal lapel and small coral-red "• REC" badge visible at the shoulders.
- EXAGGERATED EMOTION & POSE: Head-and-shoulders close-up with big readable cartoon expression — [EMOTION_AND_GESTURE, e.g. "beaming wide grin giving an enthusiastic thumbs-up with tiny warm orange sparkles around him"].
- STICKER FORMAT: Clean crisp solid pure white (#FFFFFF) background with a subtle hand-drawn sticker feel and generous outer margin (NO busy background, easy to crop/cutout).
- CHINESE CAPTION (Optional — keep <= 4 chars, bold neat hand-lettered deep pine-teal or coral-red Chinese text placed cleanly at the bottom): "[CHINESE_TEXT, e.g. 稳了！]" (or "NO text" if making a text-free sticker).
- Strictly NO black outlines, NO 3D rendering, NO flat vector gradients, NO extra random characters.
```

### 模式 S2：2×2 四连精品表情卡（1 次出 4 枚，严禁超过 4 格！）

```text
Clean 2x2 grid sticker sheet (EXACTLY 4 separate stickers arranged evenly in 2 rows x 2 columns with wide pure white #FFFFFF margins between them, zero overlap) of the EXACT same colored-pencil storybook creator [NAME] from the reference image (keep exact tousled hair, deep pine-teal #0F5257 colored-pencil outlines, rich wax-crayon texture, Tangerine-Orange #FF5E1A chore jacket collar with deep pine-teal lapel):
- Top-left: [E1_POSE_AND_TEXT, e.g. big thumbs-up grin, neat Chinese caption "稳了！"]
- Top-right: [E2_POSE_AND_TEXT, e.g. thinking with hand on chin and tiny question mark, neat Chinese caption "啥情况？"]
- Bottom-left: [E3_POSE_AND_TEXT, e.g. sweating nervously with cute awkward smile, neat Chinese caption "已老实"]
- Bottom-right: [E4_POSE_AND_TEXT, e.g. holding coffee cup with happy closed-eye smile, neat Chinese caption "摸会鱼"]
Pure solid white (#FFFFFF) background, crisp legible hand-lettered Chinese captions, NO grid lines, NO borders, NO black outlines.
```

---

## 三、微信表情包规范与一键裁切压缩脚本

微信自定义表情硬指标：**建议 `512×512` PNG/GIF，单张文件 ≤ 500KB（微信开放平台表情专辑主图 `240×240`）**。

如果用了模式 S2 生成了 2×2 四连图，可用下面一行 Python 脚本自动按四象限无损切成 4 张 `512×512` 微信表情图：

```bash
python3 -c '
from PIL import Image
im = Image.open("sticker_2x2.jpg")
w, h = im.size
mw, mh = w // 2, h // 2
boxes = [(0,0,mw,mh), (mw,0,w,mh), (0,mh,mw,h), (mw,mh,w,h)]
for i, b in enumerate(boxes, 1):
    im.crop(b).resize((512, 512), Image.LANCZOS).save(f"sticker_{i:02d}.png", optimize=True)
print("Done: 4 WeChat stickers saved.")
'
```
