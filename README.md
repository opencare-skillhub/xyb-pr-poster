# xyb-pr-poster

小胰宝 / 小X宝社区公益宣传与志愿者招募海报技能（当前版本 `v1.3.0`）。支持**三大主流形态**：

1. **单主体海报（一图说清）**：主视觉、宣传宣发、招募总览、金句卡、电影感封面
2. **多图连环画 / 套图海报（一幕一图，滑着看）**：`00 引子 → 01–06 分幕 → 07 收尾` 岗位招募与科普故事套图
3. **多图合并一图（一图看全）**：`2×3` / `2×2` / `1×4` 齐排零重叠总览图，适合朋友圈与微信群一图转发

把多套视觉风格（简约留白 Zine、Morandi 电影感、Zine 风景拼贴、Zine 影像蒸馏人文、renjian 暖橙油画棒、浅绿大纲广告展陈）整合进一套可复用工作流：

- **AI 只画无字底图 / 插画**（严防错别字与假印章）
- **HTML/CSS + Chrome `@2x` 精排中英双语文字**（默认 `1530×2720 PNG`，可选导出微信转发 `1080×1920 JPG`）
- **标准 `assets/xyb_logo.png` 原图直贴**（绝不重绘 logo）

## 目录结构

```text
xyb-pr-poster/
├── SKILL.md                          # 技能入口、铁律、路由与 5 步出图流程
├── README.md                         # 本说明与一句话部署提示词
├── CHANGELOG.md                      # 版本更新日志
├── assets/xyb_logo.png               # 小胰宝标准机器人 logo（512×512 透明底）
├── references/
│   ├── styles.md                     # 8 套风格定义、配色 Token 与 10 款手绘简称速查表
│   ├── campaign-series.md            # 套图招募系列规范（00→01–06→07 / JSON 契约 / 校验清单）
│   └── prompt-templates.md           # 各风格无字生图提示词骨架与强负面词
├── templates/
│   ├── poster_minimal_ad.html        # 模板 1：浅绿大纲广告海报（KPI + 4 样张 + 3 理由 + 一句话部署）
│   ├── poster_orange_recruit.html    # 模板 2：renjian 暖橙招募任务卡（油画棒主图 + 2×3 任务卡 + 双手尾图）
│   ├── poster_zine_minimal.html      # 模板 3：简约纸感留白微编辑 Zine 海报
│   ├── poster_morandi_cover.html     # 模板 4：Morandi 电影感 / 人文风景海报
│   ├── poster_campaign_card.html     # 模板 5：套图招募单任务卡（羽化插画 + 斜体编号 + 暖杏页脚）
│   └── poster_grid_merge.html        # 模板 6：多图合并一图总览（2×3 / 2×2 / 1×4 零重叠网格）
├── scripts/
│   ├── render_poster.py              # Chrome headless 2x 渲染 PNG + 可选轻量 JPG
│   └── check_poster.py               # 占位符 / 图片路径 / HTTPS / campaign.json / 溢出检测
└── examples/
    ├── xyb_skill_ad_poster.jpg        # 案例 1：小胰宝公众号排版技能广告海报（浅绿大纲版）
    ├── xyb_firefly_recruit_orange.jpg # 案例 2：开源萤火虫计划志愿者招募海报（暖橙版）
    ├── xyb_pr_poster_mint.jpg         # 案例 3：xyb-pr-poster 技能宣传海报（薄荷绿手绘窗景版）
    └── xyb_humor_winter_poster.jpg    # 案例 4：暖心过冬科普海报（幽默冷脸涂鸦版）
```

## 志愿者一句话部署提示词

### 推荐版（含 10 款简称口诀）

```text
请帮我克隆 https://github.com/opencare-skillhub/xyb-pr-poster.git 到 ~/.agents/skills/xyb-pr-poster。以后做小胰宝宣传或招募海报时，按 SKILL.md 选风格与模板，AI 只画无字底图/插画、中文用 HTML 渲染 2K 海报，并保留原始 xyb_logo.png；如果我直接说风格简称（暖橙/彩铅/专业/心理/墨诗/小红书/贴纸/漫绘/民俗/幽默），按 references/styles.md §7 匹配。
```

### 精简版

```text
安装技能 https://github.com/opencare-skillhub/xyb-pr-poster.git 到 ~/.agents/skills/xyb-pr-poster，后续做小胰宝海报按 SKILL.md 执行，用无字插画 + HTML 出 2K 海报并原样贴 xyb_logo.png。
```

> **10 款风格口诀**：主力三款 `暖橙 · 彩铅 · 专业` ｜ 扩展七款 `心理 · 墨诗 · 小红书 · 贴纸 · 漫绘 · 民俗 · 幽默`（详表见 `references/styles.md` §7）。
> **生图提示**：生图需要本机有可用生图能力（如 `gemini-api` 或宿主内置生图工具）；没有凭据时会自动输出完整的无字英文提示词清单，不会假装已出图。

## 致谢与许可

本技能的方法论沉淀并致谢：
- `gc-minimal-zine-poster-v0-3`（简约纸感留白微编辑）
- `zine-sam-museum` / `scenes-gathered-zine-v1-3` / `scene-distillation-zine-v1-3` / `morandi-cinematic-poster-zeejay`（Zeejay0，个人非商用）
- `renjian-guancha`（`橙暖爱` 油画棒治愈手绘预设）
- `handraw-style-router` / `handraw-style-prompter`（源自 [yang0/handraw-style](https://github.com/yang0/handraw-style)，作者 **yang0**，**MIT License with Attribution**——免费可商用，须保留原作者署名与仓库链接）
- `GCC-xyb-poster`（源自社区志愿者 **Careyww** 的 [`opencare-skillhub/GCC-xyb-poster`](https://github.com/opencare-skillhub/GCC-xyb-poster)——吸收套图叙事顺序、羽化遮罩、JSON 配置解耦与自动溢出/强调词校验思路；未复制 GCC 标志与私有插画）

> 许可边界：Zine / Minimal Zine / 橙暖爱相关视觉配方限**开源公益 / 个人非商用**，商用推广须另行授权。

❤️小胰宝社区志愿者Sam老师爱心发电，贡献本项目。
