# xyb-pr-poster

小胰宝 / 小X宝社区公益宣传与志愿者招募海报技能。把多套视觉风格（简约留白 Zine、Morandi 电影感、Zine 风景拼贴、Zine 影像蒸馏人文、renjian 暖橙油画棒、浅绿大纲广告展陈）整合进一套可复用工作流：

- **AI 只画无字底图 / 插画**（严防错别字与假印章）
- **HTML/CSS + Chrome `@2x` 精排中英双语文字**（默认 `1530×2720 PNG`，可选导出微信转发 `1080×1920 JPG`）
- **标准 `assets/xyb_logo.png` 原图直贴**（绝不重绘 logo）

## 目录结构

```text
xyb-pr-poster/
├── SKILL.md                          # 技能入口、铁律、路由与 5 步出图流程
├── README.md                         # 本说明与一句话部署提示词
├── assets/xyb_logo.png               # 小胰宝标准机器人 logo（512×512 透明底）
├── references/
│   ├── styles.md                     # 7 套风格定义与配色 Token
│   └── prompt-templates.md           # 各风格无字生图提示词骨架与强负面词
├── templates/
│   ├── poster_minimal_ad.html        # 模板 1：浅绿大纲广告海报（KPI + 4 样张 + 3 理由 + 一句话部署）
│   ├── poster_orange_recruit.html    # 模板 2：renjian 暖橙招募任务卡（油画棒主图 + 2×3 任务卡 + 双手尾图）
│   ├── poster_zine_minimal.html      # 模板 3：简约纸感留白微编辑 Zine 海报
│   └── poster_morandi_cover.html     # 模板 4：Morandi 电影感 / 人文风景海报
├── scripts/
│   ├── render_poster.py              # Chrome headless 2x 渲染 PNG + 可选轻量 JPG
│   └── check_poster.py               # 占位符 / 图片路径 / Logo / 尺寸校验
└── examples/
    ├── xyb_skill_ad_poster.jpg       # 案例 1：小胰宝公众号排版技能广告海报
    └── xyb_firefly_recruit_orange.jpg # 案例 2：开源萤火虫计划志愿者招募海报
```

## 志愿者一句话部署提示词

```text
请克隆 https://github.com/opencare-skillhub/xyb-pr-poster.git 到 ~/.agents/skills/xyb-pr-poster，以后做小胰宝宣传或招募海报时按 SKILL.md 选风格与模板，用无字背景/插画 + HTML 渲染 2K 海报，并保留原始 xyb_logo.png。
```

## 致谢与许可

本技能的方法论沉淀并致谢：
- `gc-minimal-zine-poster-v0-3`（简约纸感留白微编辑）
- `zine-sam-museum` / `scenes-gathered-zine-v1-3` / `scene-distillation-zine-v1-3` / `morandi-cinematic-poster-zeejay`（Zeejay0，个人非商用）
- `renjian-guancha`（`橙暖爱` 油画棒治愈手绘预设）
- `handraw-style-router` / `handraw-style-prompter`（源自 [yang0/handraw-style](https://github.com/yang0/handraw-style)，作者 **yang0**，**MIT License with Attribution**——免费可商用，须保留原作者署名与仓库链接）

> 许可边界：Zine / Minimal Zine / 橙暖爱相关视觉配方限**开源公益 / 个人非商用**，商用推广须另行授权。
