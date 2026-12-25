# 无字背景 / 插画提示词骨架库

> 所有提示词都必须带**强负面无字约束**（防止模型生成错别字、乱码日期、伪印章或重绘小胰宝 Logo）。中文标题与 `assets/xyb_logo.png` 一律后合成。

## 1. 浅绿大纲广告海报背景（9:16，已验证）

```text
Minimalist Japanese-museum-style paper zine poster background illustration, vertical 9:16 composition, generous calm negative space (over 75% clean open pale sage-cream cotton rag paper #f3f6f3 with subtle warm film grain and delicate fibers). Along only the outer edges and bottom-right corner, a refined editorial collage of translucent torn sage-green washi paper (#d5e7dd and #8ec2a9), soft botanical ink-line silhouettes of wheat grass and eucalyptus leaves in muted deep forest green (#1a5c48 and #2d8c6e), and a single small crisp high-chroma warm amber-coral accent circle (#e76f51) near the upper-right margin. Quiet poetic healing museum exhibition aesthetic, flat daylight print-scan texture, subtle paper deckle edges. STRICTLY NO text, NO letters, NO numbers, NO logos, NO characters, NO people, NO icons, NO watermarks, keep the entire center and middle area completely unobstructed and clean pale paper for later typography overlay.
```

## 2. renjian 暖橙油画棒主插画（16:9，已验证）

```text
Oil-Pastel Healing Illustration, warm tactile coarse-grain wax pastel strokes, soft creamy saturation, gentle naive hand-drawn figures, Persimmon Orange (#E58A2B) and Naples Yellow (#F3B65C) with a soft touch of muted slate blue dusk (#5E6E74) and tiny olive sage leaf (#6E8A5E) on a bright warm cream paper background (#FBF4E8). Wide serene scene: <在此填入具体人物与互动隐喻，避开日历/硬币等易引字物件>, generous uncluttered cream paper margins on all four sides blending into #FBF4E8. STRICTLY NO text, NO Chinese characters, NO English letters, NO numbers, NO dates, NO calendar, NO signature, NO stamp, NO watermark, NO logo, NO readable symbols.
```

## 3. renjian 暖橙点缀小图（4:3，双手萤火虫已验证）

```text
Oil-Pastel Healing Illustration, coarse-grain creamy wax pastel texture, soft naive hand-drawn warmth, Persimmon Orange (#E58A2B) and Naples Yellow (#F3B65C) with a delicate muted olive-green sprout (#6E8A5E) on a clean pure warm cream paper background (#FBF4E8). Simple poetic centered vignette: <在此填入单一温暖小物隐喻>, lots of empty clean cream negative space around the subject for effortless poster integration. Quiet, healing, hopeful, unhurried. STRICTLY NO text, NO Chinese characters, NO English letters, NO numbers, NO signatures, NO stamps, NO watermarks, NO logos, NO frames.
```

## 4. 简约纸感留白微编辑海报背景（3:5 / 9:16）

```text
Poetic flat-scanned warm paper zine background, vertical 9:16 ratio, 80% calm open ivory cotton paper with natural fibers, subtle grain, slight matte aging, diffuse daylight, no hard shadow, no border mockup. Place ONE small editorial focal element (<单一具体隐喻物，占画面 12%–20%>) offset subtly from center, carrying ONE clear high-chroma accent color (<如 cobalt blue / persimmon orange / pear green>). Risograph/letterpress print texture. STRICTLY NO text, NO letters, NO numbers, NO logos, NO watermarks, NO headlines, NO collage clutter.
```

## 5. Zine 风景实景拼贴（需传入参考照片）

```text
Gathered Scenes Zine style collage preserving the truthful focal subject and key spatial relationship of the reference photo inside a spacious warm matte paper field (vertical 3:5). Simplify peripheral foliage and repetitive detail into a few large quiet flat-ink graphic forms leaving generous negative space. Preserve a visibly hand-torn fibrous paper edge where the photo transitions into the paper illustration. Integrate ONE high-chroma accent hue derived from the scene's own geometry as compositional structure. Flat scan, zero mockup depth. STRICTLY NO text, NO letters, NO numbers, NO signatures, NO stamps, NO watermarks, NO logos.
```

## 6. Zine 影像蒸馏人文海报（不嵌入原照片）

```text
Scene Distillation minimal zine illustration, vertical 3:5, warm matte cotton paper with 70% active negative space. Express the emotional tension (<如 shelter and distance / darkness and small rising light>) using only original minimalist ink contours and ONE bold high-chroma flat color shape (<具体高饱和色>). Do not embed, trace, or recreate photographic pixels; poetic, non-commercial, flat print-scan aesthetic. STRICTLY NO text, NO letters, NO numbers, NO signatures, NO stamps, NO watermarks, NO logos.
```

## 7. 统一强负面词（支持 negative 参数的后端可直接附带）

```text
文字, 汉字, 中文字, 英文字母, 数字, 日期, 星期, 签名, 落款, 印章, 水印, logo, 标题, 商标, 货币文字, 日历数字, 任何可读的字符
```
