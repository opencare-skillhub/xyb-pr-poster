---
name: xyb-pr-poster
description: 小胰宝 / 小X宝社区公益宣传与招募海报生成技能。支持多模板、多风格（简约留白 Zine、Morandi 电影感、Zine 风景实景拼贴、Zine 影像蒸馏人文、renjian 暖橙油画棒、浅绿大纲广告展陈、handraw 手绘风格路由）。严格执行「AI 只画无字背景/插画 + 程序精排中文字 + 原始 xyb_logo.png 直贴」铁律，一键渲染 2K 海报 PNG 与微信转发轻量 JPG。
metadata:
  version: "1.3.0"
  org: "opencare-skillhub"
---

# 小胰宝公益宣传海报技能（xyb-pr-poster）

专为**小胰宝 / 小X宝社区**的开源发布、志愿者招募、活动预告、技能宣发与人文故事海报设计。

## 两条铁律（最高优先级）

1. **AI 图内禁字禁 Logo**：调用生图模型（`gemini-api -m gemini-nano-banana-3` 或宿主内置生图工具）时，只生成**无文字、无数字、无印章、无 logo**的底图或插画；中文标题、任务卡、数据条、二维码说明和部署提示词一律通过 HTML/CSS 模板 + Chrome headless `@2x` 精确渲染。
2. **XYB Logo 原图直贴**：品牌头像统一使用本技能内置的 [assets/xyb_logo.png](assets/xyb_logo.png)（512×512 透明底标准小机器人），**绝不让生图模型重绘 logo**。

## 三大主流形态（先选形态，再选画风）

1. **单主体海报（一图说清）**：一个核心视觉主体 + 一句主标题 + 极简要点，适合主视觉、宣传宣发、招募总览、金句卡、电影感封面（`poster_minimal_ad` / `poster_orange_recruit` / `poster_zine_minimal` / `poster_morandi_cover`）。
2. **多图连环画 / 套图海报（一幕一图，滑着看）**：`00 引子 → 01–06 分幕 → 07 收尾/行动`，适合招募岗位卡、照护科普连环画、患者故事、分步教程（`poster_campaign_card` + `references/campaign-series.md`）。
3. **多图合并一图（一图看全）**：把 4 或 6 张图 / 分幕齐排合并进**同一张海报**（零重叠 `2×3` / `2×2` / `1×4` 竖条），适合朋友圈与微信群一图转发、套图汇总总览、四格/六格连环画（`poster_grid_merge.html`）。

## 风格与模板路由

| 风格关键词 | 模板文件 | 视觉特征 | 适合场景 |
|---|---|---|---|
| **广告海报 / KPI / 技能宣发 / 大纲绿** | `templates/poster_minimal_ad.html` | 手作浅绿纸底 + 大字 KPI 横幅 + 齐排 4 样张（零重叠）+ 三栏价值主张 + 一句话部署框 | 开源发布、技能包推荐、版本更新宣发 |
| **暖橙 / 橙暖爱 / 招募 / 任务卡 / 人文陪伴** | `templates/poster_orange_recruit.html` | `renjian-guancha` 暖橙油画棒插画 + `#FBF4E8` 暖米底 + 暖阳圆盘 + 2×3 任务卡 + 双手萤火虫尾图 | 志愿者招募、公益项目任务卡、照护陪伴宣传 |
| **简约 / 纸感留白 / 微编辑 / 诗性** | `templates/poster_zine_minimal.html` | 70–90% 暖纸大留白 + 单一视觉焦点 + 1 处高饱和点缀色 + 克制双语微排版 | 金句卡、活动预告、轻量品牌宣导、纪念日海报 |
| **Morandi / 电影感 / 风景 / 纪实人文** | `templates/poster_morandi_cover.html` | 全幅真实照片/氛围画 + 低饱和电影感衬线大字 + 极简元信息 | 线下活动回顾、展厅/人物/城市纪实、故事封面 |
| **实景拼贴（Zine 风景）** | 参考 `references/styles.md` §5 | 真实照片作锚 + 手撕纤维纸边 + 大面积简化插画场 + 单色结构 | 活动实拍再创作、医院/社区/风景海报 |
| **影像蒸馏（Zine 人文）** | 参考 `references/styles.md` §6 | 不嵌入照片，只提炼情绪内核与抽象隐喻 + 墨线与饱和色块 | 公益议题、患者心声、情绪支持概念海报 |
| **手绘选风（10 款简称）** | 参考 `references/styles.md` §7 | 主力 3 款：**暖橙 / 彩铅 / 专业**；扩展 7 款：**心理 / 墨诗 / 小红书 / 贴纸 / 漫绘 / 民俗 / 幽默** | 直接喊简称即可选风，无需背 396 个编号 |
| **套图 / 连环画 / 多图轮播 / 联名招募** | `templates/poster_campaign_card.html` + `references/campaign-series.md` | 温暖羊皮纸系 `00 引子 → 01–06 一幕一图 → 07 收尾/行动` + 羽化遮罩插画 + 暖杏统一页脚 + `campaign.json` 驱动 | 岗位招募套图、照护科普连环画、患者故事与分步教程（致谢 Careyww / `GCC-xyb-poster`） |
| **多图合并一图 / 拼图总览 / 四格·六格合图** | `templates/poster_grid_merge.html` | 齐排零重叠圆角卡片网格（支持 `grid-2x3` / `grid-2x2` / `grid-1x4`）+ 左上角编号徽标 + 暖米/浅绿双色主题切换 + 统一页脚 | 套图汇总总览、四格/六格科普漫、活动精选拼图、朋友圈/微信群一图转发 |

> 完整配色 Token、布局原则与避坑点见 `references/styles.md`；各风格无字生图提示词骨架见 `references/prompt-templates.md`。

## 标准执行流程（5 步出图）

1. **先定内容与数据边界**：提炼主标题（≤10 字）、副标题/一句定位、最多 4 个核心 KPI、卡片清单（每卡 1 句核心目标）和「讨论稿 / 暂定 / 待确认」等诚实边界；严禁编造数字、姓名、二维码或承诺。
2. **选风格与构图**：按上表挑 1 套模板与配色。**严禁卡片斜向堆叠互相遮挡文字/标签**；优先采用齐排网格（4 栏样张 / 2×3 任务卡 / 3 栏价值主张）。
3. **生成无字背景或插画**：
   - 使用 `references/prompt-templates.md` 对应的无字提示词；
   - 默认后端：本机有 `gemini-api` 时用 `gemini-api image "<prompt>" -m gemini-nano-banana-3 --aspect-ratio 9:16 --image-size 2K --out bg.jpg`（横幅插画用 `16:9` 或 `4:3`）；
   - 无生图凭据时先跑 `which gemini-api && gemini-api whoami`，不可用则输出完整提示词清单，不假装已生图。
4. **填模板并渲染 2K 海报**：
   ```bash
   python3 scripts/render_poster.py <filled.html> <output.png> --jpg <output_wx.jpg>
   ```
   默认逻辑画布 `765×1360 @2x` = **`1530×2720 PNG`**；加 `--jpg` 自动另出适合微信转发的 `1080×1920` 轻量 JPG。
5. **验收（必做）**：
   - 跑 `python3 scripts/check_poster.py <filled.html> <output.png>` 检查无占位符残留、logo 存在、尺寸正确；
   - **亲自用读图工具目视检查成图**：确认无文字截断、无孤字难看折行、草纹/插画不压关键文字、logo 清晰未变形。

## 许可与致谢

本技能沉淀并致谢以下开源/社区技能的方法论（限**开源公益 / 个人非商用**，商用推广另行授权）：
- `gc-minimal-zine-poster-v0-3`（简约纸感留白微编辑海报）
- `zine-sam-museum` / `scenes-gathered-zine-v1-3` / `scene-distillation-zine-v1-3` / `morandi-cinematic-poster-zeejay`（Zine 风景拼贴 / 影像蒸馏 / Morandi 电影感）
- `renjian-guancha`（`橙暖爱` 油画棒治愈手绘与暖阳配色 token）
- `handraw-style-router` / `handraw-style-prompter`（源自 [yang0/handraw-style](https://github.com/yang0/handraw-style)，作者 **yang0**，**MIT License with Attribution**——免费可商用，须保留原作者署名与仓库链接）
- `GCC-xyb-poster`（源自社区志愿者 **Careyww** 的 [`opencare-skillhub/GCC-xyb-poster`](https://github.com/opencare-skillhub/GCC-xyb-poster)——吸收其套图叙事顺序、羽化遮罩、JSON 配置解耦与自动溢出/强调词校验思路；未复制 GCC 标志与私有插画）
