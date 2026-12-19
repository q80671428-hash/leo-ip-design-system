# 实测可用的 4 类生图 Prompt 模板 (`prompt-recipes.md`)

> 适用工具：Google Flow (Nano Banana Pro / Nano Banana 2)、Gemini Image、Midjourney 等支持参考图一致性的生图工具。

---

## Recipe 1：1:1 官方定版胸像（从 0 生成，绝不喂真人照片）

**参数**：Aspect Ratio `1:1`，无参考图（首张创世母版）。

```text
Original charming hand-drawn colored-pencil and soft wax-crayon storybook cartoon avatar of a friendly young-adult indie creator named [NAME], centered bust portrait on a clean warm ivory paper (#FFFDF7) background with generous whitespace and no text. ALL outlines are hand-drawn in rich [OUTLINE_COLOR] ([OUTLINE_HEX]) colored pencil (NEVER harsh black outlines), with rich deeply saturated diagonal crayon shading and subtle white paper grain peeking through. [HAIR_DESCRIPTION] with crisp white colored-pencil highlight strokes, expressive arched [OUTLINE_COLOR] eyebrows, bright oval eyes with tiny white sparkles, minimal cute curved nose line, sunny open-mouthed friendly grin, soft rosy crayon blush cheeks. Wearing a stylish layered creator outfit: [OUTERWEAR_DESCRIPTION_WITH_HEX] layered cleanly over a crisp warm ivory-white (#FFFDF7) crewneck t-shirt, with [SIGNATURE_PIN_BADGE] clipped on the chest pocket. Bright, airy, high-saturation artistic editorial picture-book style. Strictly NO black outlines, NO flat vector fills, NO 3D rendering, NO realistic photo, NO neon colors, NO text.
```

---

## Recipe 2：局部换装 / 改色（锁死满意的脸部，只改衣服或鞋裤）

**参数**：挂载你满意的那张底图作为**唯一参考图**，Aspect Ratio 与原图一致。

```text
Keep the EXACT same character, face, hairstyle, expression, pose, body proportion, [OUTLINE_COLOR] colored-pencil linework, rich wax-crayon shading texture, and clean warm ivory paper (#FFFDF7) background from the reference image. Change ONLY [SPECIFIC_PART_TO_CHANGE, e.g. "the outfit into..." or "the bottom of the jeans and the shoes: REMOVE the rolled cuffs completely so the relaxed-fit vintage medium-wash indigo straight-wide denim jeans are FULL-LENGTH and UNCUFFED, draping naturally over classic wheat-tan Timberland work boots with only the rounded toes and chunky lug soles peeking out"]. Strictly keep everything else identical. Single character only, no text.
```

---

## Recipe 3：3:4 单张全身定妆 / 动作图（每次只生 1 个动作，严禁多宫格！）

**参数**：挂载定版 1:1 头像（或已定版 3:4 全身母版）作为参考图，Aspect Ratio `3:4`。

```text
Full-body single-pose hand-drawn colored-pencil and soft wax-crayon Japanese Cityboy editorial magazine illustration of the EXACT same young-adult creator [NAME] from the reference image (keep exact same face, hair, expression, [OUTLINE_COLOR] colored-pencil outlines, and clean warm ivory paper #FFFDF7 background). STRICT BODY PROPORTION: balanced 4.5-to-5-head-tall stylish young-adult proportion — natural adult shoulders, jacket hem ending cleanly at the hip, relaxed confident stance (NEVER short/childlike, NEVER awkwardly stretched/stiff). [SINGLE_POSE_DESCRIPTION, e.g. "Standing naturally head-to-toe in the center, smiling warmly and waving hello with one hand, other hand relaxed in pocket" / "Holding both hands up near eyes forming an L-shaped director viewfinder frame" / "Leaning forward excitedly to press a chunky studio REC button on a minimalist pedestal"]. Wearing the EXACT same outfit: [FULL_OUTFIT_AND_FOOTWEAR_DESCRIPTION]. Single character only, centered head-to-toe, generous whitespace, rich saturated colored-pencil texture, no text.
```

---

## Recipe 4：16:9 公众号 / 博客概念隐喻配图（单图单概念，拒绝 PPT 感）

**参数**：挂载定版头像或全身母版作为参考图，Aspect Ratio `16:9`。

```text
Clean 16:9 editorial picture-book metaphor illustration on a clean warm ivory-white (#FFFDF7) background with generous 45% whitespace, drawn in textured colored-pencil and soft wax-crayon with rich [OUTLINE_COLOR] ([OUTLINE_HEX]) hand-drawn colored outlines (NEVER black outlines).
- Visual Metaphor (single witty concept):
  - Left side: [LEFT_PAIN_POINT_METAPHOR]
  - Center: the EXACT same cartoon creator [NAME] from the reference image (4.5-to-5-head-tall proportion, exact same face, hair, and full outfit) actively performing [CORE_ACTION_METAPHOR]
  - Right side: [RIGHT_RESULT_METAPHOR]
- Minimal hand-written Chinese annotations (ONLY 2-3 crisp short labels, <= 6 chars each, no typos, no top-left title, no PPT boxes):
  - [LABEL_1]
  - [LABEL_2]
  - [LABEL_3]
Rich saturated editorial colored-pencil texture, generous breathing room, no extra text.
```
