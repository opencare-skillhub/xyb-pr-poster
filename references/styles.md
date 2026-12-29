# xyb-pr-poster 风格与配色指南（8 套体系）

> 统一原则：**AI 只负责无字纸感底图 / 插画；中英文排版、KPI 数字、任务卡与小胰宝 Logo 由 HTML 模板精准合成。**

## 1. 浅绿大纲广告展陈（`poster_minimal_ad.html`）
- **定位**：开源技能发布、版本更新、社区工具宣发。
- **核心结构**：深绿 Release 标签 → 大字宋体主标题 → **4 格 KPI 横幅** → **4 栏齐排真实样张（零重叠）** → **3 栏核心价值主张** → **一句话部署提示词框** → 底部 XYB Logo 品牌卡。
- **配色 Token**：页底 `#f3f6f3` / 深主绿 `#1a5c48` / 主绿 `#2d8c6e` / 暖珊瑚 `#e76f51` / 暖橙字 `#c0562e` / 浅绿卡 `rgba(241,248,245,0.9)` / 暖底卡 `rgba(255,250,245,0.9)`。
- **构图铁律**：样张与卡片**严禁斜向堆叠遮挡文字或标签**；若背景有草纹/植物线稿，底部文字铭牌须加浅白柔底（`rgba(247,250,247,0.88)`）。

## 2. renjian 暖橙油画棒（`poster_orange_recruit.html`）
- **来源**：`renjian-guancha` 的 **`橙暖爱`** 预设（#196 油画棒治愈手绘 × 柿子橙 + 那不勒斯黄，**禁止把编号写进生图提示词**）。
- **定位**：志愿者招募、公益项目任务卡、医患照护与陪伴主题。
- **视觉特征**：粗颗粒蜡质色块、奶油高饱和、拙朴温暖人物；冷色仅留极少石板灰/苔绿点缀「苦」，主调永远是暖阳透光；顶部配一轮暖阳圆盘。
- **配色 Token**：
  ```css
  --bg: #FBF4E8; --card: #FFFBF4; --line: #EEDFC6; --line2: #E0CBA6;
  --ink: #2C2620; --ink2: #463D30; --muted: #7C6F5B; --faint: #A99B82;
  --sun: #E58A2B; --sun2: #F3B65C; --ember: #C3602A; --grow: #6E8A5E; --slate: #5E6E74;
  ```
- **已验证实景**：《开源萤火虫计划｜小胰宝社区运营任务卡》（见 `examples/xyb_firefly_recruit_orange.jpg`）。

## 3. 简约纸感留白 Zine（`poster_zine_minimal.html`）
- **来源**：`gc-minimal-zine-poster-v0-3`（诗性纸感留白微编辑海报）。
- **定位**：金句卡、节气/纪念日、轻量科普预告、公益理念表达。
- **固定基因**：
  - **70%–90% 开放暖纸留白**，单一视觉事件占画面 **8%–25%**；
  - 平面扫描感、柔光低中对比，**不要硬阴影、3D、商业广告式堆砌**；
  - **单一高饱和点缀色**（钴蓝 / 柠檬黄 / 梨绿 / 柿子橙 / 番茄红），占全幅 0.8%–2.5% 或视觉簇 15%–35%；
  - 文字克制，像便签/档案/书页眉题。

## 4. Morandi 电影感 / 人文风景（`poster_morandi_cover.html`）
- **来源**：`morandi-cinematic-poster-zeejay` + `zine-sam-museum`。
- **定位**：线下活动回顾、展厅/器物/城市风景、人物故事封面。
- **构图原型（5 选 1）**：Bottom-anchor（下锚标题）、Top-proclamation（上宣标题）、Central-emblem（居中徽章）、Integrated-axis（贴合地平线/建筑轴线）、Edge-scale（出界大字）。
- **铁律**：保持原图/风景主体完整明确，**不遮挡人脸、器物与关键地标**；最多两套字体（衬线标题 + 极简辅助/等宽元信息）；不加虚构奖项/桂冠标志。

## 5. 实景拼贴 · Zine 风景（按需生图 + 程序叠字）
- **来源**：`scenes-gathered-zine-v1-3`（作者 Zeejay0）。
- **口诀**：**真景为锚、插画成场、色彩成结构、撕纸成界、纸面会呼吸**。
- **做法**：保留照片最核心的空间关系（约删去 60%–80% 繁杂枝叶/人群细节），边缘做明显**手撕纤维纸边**，延伸为大面积极简抽象插画场，并把**单一高饱和色**绑定在原景形状上（如门框、天空带、枝条）。

## 6. 影像蒸馏 · Zine 人文（按需生图 + 程序叠字）
- **来源**：`scene-distillation-zine-v1-3`（作者 Zeejay0）。
- **口诀**：`事实 → 情绪余韵 → 艺术命题 → 核心张力 → 视觉隐喻 → 留白开口`。
- **做法**：**不嵌入原照片**，只提炼 2–4 个语义锚点（如近/远、庇护/疏离、暗夜/微光），用墨线轮廓 + 大面积留白 + 单一高饱和色块（支持「单色块模式」）重新创作。

## 7. Handraw 10 款社区精选速查表（简称口诀版）
- **来源**：`yang0/handraw-style`（`v1.9.26`，396 款中严选 10 款；MIT License with Attribution——免费可商用，须保留原作者 **yang0** 署名与仓库链接）。
- **记忆口诀**：**主力三款「暖橙 · 彩铅 · 专业」**，扩展七款 **「心理 · 墨诗 · 小红书 · 贴纸 · 漫绘 · 民俗 · 幽默」**。做图时直接喊简称，无需背编号。

### 主力 3 款（小胰宝主号日常闭眼用）
| 简称 | 编号 | 风格名 | 适合场景 |
|---|---|---|---|
| **暖橙** | `FH-034` | 油画棒治愈手绘（`Oil-Pastel Healing Illustration`） | 志愿者招募、公益陪伴（`橙暖爱` 同款核心风） |
| **彩铅** | `FH-015` | 彩铅日记（`Colored Pencil Diary`） | 日常照护、营养科普、温馨薄荷/米白风 |
| **专业** | `FA-002` | 智性单线概念社论（`Conceptual Continuous-Line Editorial`） | 医学机制、前沿研究、临床解读 |

### 扩展 7 款（按栏目/社区切换）
| 简称 | 编号 | 风格名 | 适合场景 |
|---|---|---|---|
| **心理** | `FA-021` | 柔和水彩手记（`Watercolor Handwritten Life Notes`） | 心理子社区、情绪支持 |
| **墨诗** | `FA-038` | 极简诗意墨线小品（`Minimalist Poetic Ink Line Doodle`） | 长文随笔、人间观察 |
| **小红书** | `FH-013` | 双色孔版手绘（`Two-Color Risograph Drawing`） | 小红书封面、播客、开源快讯 |
| **贴纸** | `FB-023` | 手绘水彩贴纸（`Whimsical Watercolor Die-Cut Sticker Cartoon`） | 新手教程、步骤图标、病友群标 |
| **漫绘** | `FE-032` | 细腻青春叙事漫画（`Delicate Youth Narrative Comic`） | 人物访谈、校园招募、病友故事 |
| **民俗** | `FB-013` | 民俗线描植物绘本（`Folk-Line Decorative Storybook`） | 博物馆、器物、文化人文线 |
| **幽默** | `FA-001` | 松散冷幽默涂鸦（`Playful Deadpan Doodle`） | 辟谣、问答、轻松互动 |

> 注：提示词中**不要写 `FH-034` 等编号**，只取对应 `generation_name` 与视觉特征；需要更多风格时再查 `~/.agents/skills/handraw-style-prompter/references/styles.json`。

## 8. 套图招募系列 · 温暖羊皮纸（`poster_campaign_card.html`）
- **简称**：**`套图`**（联名活动 / 多岗位轮播招募 / 申请指南系列）。
- **来源**：致谢社区志愿者 **Careyww** 的 [`opencare-skillhub/GCC-xyb-poster`](https://github.com/opencare-skillhub/GCC-xyb-poster)（仅吸收结构顺序、羽化遮罩、配置解耦与校验门禁，未复制 GCC 标志与私有插画）。
- **完整规范**：见同目录 [campaign-series.md](campaign-series.md)（`00→01–06→07` 顺序、`campaign.json` 最小契约、暖米 `#FAF2E2` + 深林绿 `#1E4D3E` + 柿子橙 `#BA521B` + 暖杏页脚 `#FAE7C9`）。
