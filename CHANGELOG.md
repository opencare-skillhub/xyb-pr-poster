# 更新日志（CHANGELOG）

本项目遵循语义化版本号规范，记录 `xyb-pr-poster` 技能的模板、脚本与规范演进。

## v1.3.0（2026-12-29）

### 新增
- 新增 **模板 6：`templates/poster_grid_merge.html`**（多图合并一图 / 一图看全）
  - 支持三种齐排零重叠网格：`grid-2x3`（默认 6 格，适配 `01–06` 套图汇总）、`grid-2x2`（4 格）、`grid-1x4`（竖向四格漫）
  - 内置暖米羊皮纸与浅绿大纲双色 `:root` 主题变量，一键切换
  - 编号徽标移至标题左侧，避免压住图片内容；图片默认 `object-position: top center` 保证长海报从顶部裁切
- 新增 `CHANGELOG.md` 版本更新日志

### 优化
- `SKILL.md` 将「两大主流形态」升级为「**三大主流形态**」（单主体 / 多图连环画 / 多图合并一图），并在路由表补充对应入口
- `references/campaign-series.md` 汇总页说明关联 `templates/poster_grid_merge.html`
- `README.md` 首页补充三大主流形态说明、当前版本号与 `CHANGELOG.md` 目录项

### 验证
- `check_poster.py --check-overflow` 实渲检测通过（`1530×2720`，横向溢出命中 0 处）
- 目视复核修复了 `.grid-wrap` 缺少 `min-height: 0` 导致 5–6 格与页脚被顶出画布的问题

## v1.2.0（2026-12-29）

### 新增
- 吸收社区志愿者 Careyww（[`opencare-skillhub/GCC-xyb-poster`](https://github.com/opencare-skillhub/GCC-xyb-poster)）设计规范（去联名化，未复制 GCC 标志与私有插画）：
  - `references/campaign-series.md`：套图叙事顺序（`00→01–06→07`）、`campaign.json` 最小契约、羽化遮罩、暖米羊皮纸配色 Token 与招募合规清单
  - `templates/poster_campaign_card.html`：3:4 套图单任务卡模板（`765×1020 @2x`）
- `scripts/check_poster.py` 升级：新增 HTTPS 链接校验、`--campaign <json>` 必填字段与标题强调词校验、`--check-overflow` 无头 Chrome 横向溢出检测

### 优化
- 明确单主体海报与多图连环画/套图两大主流形态（`169de0c`）

## v1.1.0（2026-12-29）

### 新增
- `examples/` 新增两张实测 Demo 海报：`xyb_pr_poster_mint.jpg`（薄荷绿手绘窗景版）与 `xyb_humor_winter_poster.jpg`（幽默冷脸涂鸦版）
- `references/styles.md` 新增 10 款 Handraw 社区精选 2 字简称速查表（主力 3 款 `暖橙 · 彩铅 · 专业`；扩展 7 款 `心理 · 墨诗 · 小红书 · 贴纸 · 漫绘 · 民俗 · 幽默`）

### 优化
- 补充 `yang0/handraw-style` MIT 署名与仓库链接
- 更新志愿者一句话部署提示词（含 10 款简称与生图降级说明）
- `README.md` 致谢区新增 Sam 老师贡献感谢

## v1.0.0（2026-12-25）

### 初始发布
- 初始化 `xyb-pr-poster` 技能骨架与两条铁律（AI 图内禁字禁 Logo、标准 `assets/xyb_logo.png` 原图直贴）
- 内置 4 套 HTML 模板：`poster_minimal_ad.html`、`poster_orange_recruit.html`、`poster_zine_minimal.html`、`poster_morandi_cover.html`
- 内置 `scripts/render_poster.py`（Chrome headless `@2x` 渲染 PNG + 可选微信轻量 JPG）与 `scripts/check_poster.py`
- 内置 `examples/xyb_skill_ad_poster.jpg` 与 `examples/xyb_firefly_recruit_orange.jpg`
