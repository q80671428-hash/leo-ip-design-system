# Leo IP Design System — 彩铅绘本风个人品牌 IP 设计 Skill

> 一套开箱即用、可完全复用的 **AI Agent Skill**，帮助你从 0 到 1 打造 **100% 原创、拒绝仿真人、拒绝廉价表情包、跨图永不跑偏** 的彩铅/蜡笔绘本风个人卡通 IP，并无缝落地到公众号、X、小红书与个人网站。

---

## 成品效果展示（Leo 官方 B1 定版范例）

> 配色：`阳光橘红 #FF5E1A`（60%）× `深墨青 #0F5257`（30%，全图彩铅描边）× `珊瑚红 #F94144`（10%，REC 徽章）× `暖奶油纸 #FFFDF7`
> 穿搭与比例：翻领撞色工装夹克 + 奶油白内搭 T 恤 + 不卷边复古水洗牛仔裤 + Timberland 大黄靴（裤脚自然盖靴筒）+ **4.5–5 头身青年创作者黄金比例**

<p align="center">
  <img src="assets/leo-avatar-b1.jpg" alt="Leo 1:1 官方定版彩铅头像" width="210" />
  <img src="assets/leo-pose-wave.jpg" alt="Leo 正面挥手全身定妆图" width="160" />
  <img src="assets/leo-pose-viewfinder.jpg" alt="Leo 微侧身导演取景框全身图" width="160" />
  <img src="assets/leo-pose-rec.jpg" alt="Leo 侧身按 REC 键动态全身图" width="160" />
</p>
<p align="center">
  <img src="assets/leo-editorial-demo.jpg" alt="Leo 16:9 公众号概念隐喻配图：原始录屏一键聚焦成30秒大片" width="720" />
</p>
<p align="center">
  <img src="assets/leo-wardrobe-w2-cafe.jpg" alt="Leo 锁脸换装实测：W2 咖啡馆复古翡翠绿针织开衫" width="240" />
  &nbsp;&nbsp;
  <img src="assets/leo-sticker-sheet-2x2.jpg" alt="Leo 2x2 微信表情包实测：稳了！/啥情况？/已老实/等我录屏" width="320" />
</p>

---

## 为什么做这个 Skill？

很多独立开发者、创作者想用 AI 做一个属于自己的个人 IP，但几乎都会踩进以下 5 个坑：

1. **直接喂真人照片转卡通** → 画出来像写实滤镜/仿真人 AI 头像，毫无 IP 灵气；
2. **躲避写实做成极简扁平小人** → 粗黑死板描边 + 塑料平涂，像大街上随处可见的通用表情包；
3. **单穿纯色 T 恤 + 荧光色** → 荧光色上暖白纸直接发酸显脏，纯色圆领 T 恤像文化衫；
4. **一张图里塞 4 个动作（四宫格）** → 脸部、手指、衣服细节疯狂变形；
5. **全身身材比例失控** → 太矮（2.5 头身）像未成年小学生，太高（7 头身）像僵硬模特。

本 Skill 把上述 5 条实战踩坑经验全部沉淀成了硬性规则与可复用 Prompt 模板，**不仅服务于 Leo 个人品牌，更支持任何人 5 分钟定制出 100% 属于自己的原创 IP**。

---

## 快速安装（Claude Code / Codex / Antigravity）

```bash
git clone https://github.com/q80671428-hash/leo-ip-design-system.git
```

复制到你使用的 Agent Skills 目录：

```bash
# Antigravity / Gemini
cp -R ./leo-ip-design-system ~/.gemini/config/skills/leo-brand-design

# Claude Code
cp -R ./leo-ip-design-system ~/.claude/skills/leo-brand-design

# Codex
cp -R ./leo-ip-design-system "${CODEX_HOME:-$HOME/.codex}/skills/leo-brand-design"
```

---

## 怎么用（两种用法）

### 用法 1：定制你自己的 100% 原创个人 IP（推荐）

安装后直接对 AI 说：

```text
使用 leo-brand-design skill，按模式 B 帮我从零设计一个属于我自己的彩铅绘本风个人 IP。
先问我发型、高饱和三色偏好、日常穿搭/鞋履和个人标志符号，然后先帮我定版 1:1 头像，再单张生成 3:4 全身定妆图。
```

也可以直接复制 [references/brand-dna-template.md](references/brand-dna-template.md) 填好你的特征和配色，让 AI 按 [references/prompt-recipes.md](references/prompt-recipes.md) 一步步出图。

### 用法 2：生成 16:9 公众号 / X 概念隐喻配图

当你定版了自己的头像和全身母版后，直接对 AI 说：

```text
使用 leo-brand-design skill，用我的定版角色母版，为下面这段文章观点生成一张 16:9 纯暖白底彩铅绘本概念隐喻配图（留白 45%，只放 3 个中文手写短词标注）：

<粘贴你的文章段落>
```

### 用法 3：一键锁脸换装（不换人、不跑比例）

```text
使用 leo-brand-design skill 的换装系统（wardrobe-system.md），保持我的定版角色脸部、4.5-5 头身和个人符号不变，帮我换上 W2 咖啡馆复古翡翠绿针织开衫叠穿穿搭，手拿一杯咖啡。
```

### 用法 4：生成个人专属微信表情包（支持自动切图）

```text
使用 leo-brand-design skill 的表情包系统（sticker-pack-system.md），用我的定版头像生成一张 2×2 微信表情包四连卡（稳了！/ 啥情况？/ 已老实 / 等我录屏），并帮我切成 4 张 512x512 微信可用表情。
```

### 用法 5：生成零穿帮原生 2D 动图与微信动态表情包（透明底 GIF ≤ 500 KB）

```text
使用 leo-brand-design skill 的原生 2D 动图系统（animated-sticker-system.md），用我带完整袖口的定版全身图做 9:16 首尾帧生成无缝循环 2D 动画，并用 scripts/build_wechat_dynamic_gif.py 编译成 240x240 透明底带白边的微信动态表情 GIF。
```

---

## 仓库目录结构

```text
leo-ip-design-system/
├── SKILL.md                           # Agent Skill 主入口（双模式工作流 + 5 条审美铁律）
├── README.md                          # 使用说明与效果展示
├── LICENSE                            # MIT 开源协议
├── assets/
│   ├── leo-avatar-b1.jpg              # 示范母版：1:1 官方定版彩铅头像
│   └── leo-pose-wave.jpg              # 示范母版：3:4 全身定妆图（4.5-5 头身 + Timberland）
└── references/
    ├── brand-dna-template.md          # 供其他人自定义个人 IP 的空白 Brand DNA 模板 + 4 套高饱和色板
    ├── leo-b1-preset.md               # Leo 官方 B1 定版完整设定（示范样例）
    ├── prompt-recipes.md              # 4 类实战 Prompt 模板（胸像 / 局部换装 / 单张全身 / 16:9 隐喻配图）
    ├── wardrobe-system.md             # 锁脸换装系统（6 套叠穿衣橱预设 + 换装 Prompt + 质检清单）
    ├── sticker-pack-system.md         # 微信静态表情包系统（12 枚高频词库 + 1:1 / 2x2 模板）
    ├── animated-sticker-system.md     # 原生 2D 动图与微信动态表情包系统（9:16 完整袖口首尾帧规范）
    ├── anti-patterns.md               # 5 大视觉避坑对照表与质量验收清单
    └── wechat-theme-tokens.md         # 公众号「画廊白墙法则」（排版与 IP 配色解耦防审疲）
└── scripts/
    ├── build_wechat_sticker_pack.py   # 一键编译微信 16 枚静态表情开放平台全套透明底提审包
    └── build_wechat_dynamic_gif.py    # 一键将 Flow MP4 编译为 240x240 透明底白边微信动态 GIF (<=500KB)
```

---

## 致谢与灵感

本设计系统的思路受 [esther-design-system](https://github.com/esthersjw/esther-design-system)（手绘彩铅绘本语言与 60/30/10 克制原则）与 [ian-xiaohei-illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations)（16:9 概念隐喻正文配图方法论）启发，所有角色形象、配色方案、叠穿穿搭、身材比例铁律与工作流均为 100% 独立原创。

## License

MIT
