# 个人 IP 换装系统 (`wardrobe-system.md`)

> **核心铁律：换装不换人（Identity Lock）**
> 无论怎么换穿搭、换季节、换场景，以下 5 个身份锚点**必须 100% 锁死不变**：
> 1. **脸部与发型**：挂载定版头像（如 `assets/leo-avatar-b1.jpg`）或全身母版（如 `assets/leo-pose-wave.jpg`）作唯一人物参考，脸型、眉眼、微笑、蓬松短发与白色彩铅高光绝对不变；
> 2. **画风与彩色描边**：保持手绘彩铅 + 软蜡笔绘本肌理，**全图维持品牌深色彩色描边**（如深墨青 `#0F5257`），绝不退化成死黑线或平涂；
> 3. **身材比例**：全身换装严格锁死 **4.5–5 头身青年创作者黄金比例**；
> 4. **叠穿层次原则**：永远采用「外搭 + 内搭」或「领型/撞色/配饰」层次穿搭，**拒绝光秃秃的纯色圆领文化衫**，拒绝荧光色；
> 5. **个人记忆锚点保留至少 1 处**：如胸口的 `• REC` 徽章、不卷边裤脚盖靴筒的 Timberland 大黄靴、或招牌橘红/深墨青点缀，确保换了衣服别人依然 1 秒认出「这就是 Leo」。

---

## 一、6 套开箱即用的高饱和叠穿衣橱预设（Leo 示范 / 任何人可套用）

| 场景编号 | 场景主题 | 叠穿穿搭配方（高饱和印刷级） | 保留的个人记忆锚点 |
| :--- | :--- | :--- | :--- |
| **W1** | **日常经典（官方 B1）** | 阳光橘红 `#FF5E1A` 翻领工装夹克（深墨青撞色领）+ 奶油白 T 恤 + 不卷边复古水洗牛仔裤 + Timberland 大黄靴 | 全套官方锚点 + `• REC` 胸针 |
| **W2** | **咖啡馆松弛 / 写作日** | 复古翡翠绿 `#009B72` 粗针织开衫（琥珀金纽扣）+ 奶油白条纹内搭 T + 暖卡其宽松直筒裤 + Timberland 大黄靴 | 领口别着 `• REC` 徽章 + 大黄靴 |
| **W3** | **产品发布 / 科技分享** | 深墨青 `#0F5257` 利落哈灵顿立领夹克 + 阳光橘红 `#FF5E1A` 露出领口内搭 + 不卷边深水洗牛仔裤 + Timberland 大黄靴 | 橘红内搭呼应主色 + `• REC` 胸针 |
| **W4** | **夏日清爽 Cityboy** | 复古条纹或低饱和奶油白短袖古巴领衬衫（敞开叠穿）+ 阳光橘红 `#FF5E1A` 胸口小标白 T + 宽松不卷边浅蓝水洗牛仔裤 + 复古帆布鞋/大黄靴 | `• REC` 胸针 + 阳光橘红点缀 |
| **W5** | **秋冬户外 / 灵感采风** | 阳光橘红 `#FF5E1A` 复古绗缝羽绒马甲 + 奶油白厚卫衣 + 不卷边复古水洗牛仔裤 + Timberland 大黄靴 + 脖挂迷你胶片/录屏相机 | 橘红马甲 + 大黄靴 + 相机 |
| **W6** | **节日 / 纪念日限定** | 复古番茄红 `#E63946` 学院风棒球夹克（奶油白袖拼接）+ 奶油白内搭 + 不卷边深丹宁牛仔裤 + Timberland 大黄靴 | 左胸 `• REC` 刺绣章 + 大黄靴 |

---

## 二、标准换装英文 Prompt 模板（单张执行，零变形）

**使用方式**：挂载定版全身母版（如 `assets/leo-pose-wave.jpg`）或定版头像（`assets/leo-avatar-b1.jpg`）作为参考图；若用户额外提供了参考穿搭照片，可同时挂载并注明「仅参考第二张图的服装版型」。

```text
Outfit swap illustration of the EXACT same young-adult creator [NAME] from the reference image:
- STRICT IDENTITY LOCK: Keep the EXACT same face, tousled hair, sparkling eyes, eyebrows, nose, sunny expression, 4.5-to-5-head-tall young-adult proportion, [OUTLINE_COLOR] (#0F5257) hand-drawn colored-pencil outlines, rich wax-crayon texture, and clean warm ivory paper (#FFFDF7) background.
- NEW OUTFIT (Replace ONLY the clothing): Dress the character in [NEW_LAYERED_OUTFIT_DESCRIPTION_WITH_HEX_COLORS], keeping the signature small coral-red "• REC" enamel pin badge on the left chest and [FOOTWEAR_RULE, e.g. "full-length UNCUFFED relaxed denim/trousers draping naturally over classic wheat-tan Timberland work boots with only the rounded toes and lug soles peeking out"].
- POSE: [SINGLE_POSE_DESCRIPTION, e.g. "Relaxed standing pose holding a takeaway coffee cup in one hand, other hand in pocket"].
- RULES: Single character only (3:4 full-body or 1:1 bust), rich saturated editorial colored-pencil shading, strictly NO black outlines, NO neon colors, NO flat vector fills, NO text.
```

---

## 三、换装质检清单（3 秒核对）

- [ ] 遮住衣服只看脸，还是 100% 同一个人吗？
- [ ] 衣服是否有清晰的领型/叠穿层次（不单薄、不发灰）？
- [ ] 是否保留了至少 1 个标志性个人符号（如 `• REC` 徽章或 Timberland 大黄靴）？
- [ ] 全身图是否依然稳在 4.5–5 头身？
