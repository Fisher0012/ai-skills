# `editorial-card-studio` 安装与使用规则手册

`editorial-card-studio` 是为你个人多项目内容生产量身打造的 **Design-System-Driven 编程式图文技能**（个人干净版权，无 AGPL 传染风险）。

它将**视觉风格（`DESIGN.md` + `tokens.css`）**、**模块化母版（`deck-shell.html`）**与**图文内容（`deck.json`）**彻底解耦，并内置中文 CJK 排版护栏、参考图测色脚本与 Playwright 6 规则 DOM 质检门禁。

## 1. 架构一览

- `SKILL.md`：AI 执行的 5 步流水线（定调 → 拆卡 → 护栏 → 渲染过检 → 视觉自检）。
- `references/design-system-and-cjk.md`：中文排版铁律（正文字号 ≥28px、行高 1.7–1.8、禁负字距/伪斜体、反 AI 味黑名单）。
- `references/reference-to-tokens.md`：参考图/参考网页 → `DESIGN.md` + `tokens.css` 逆向提取规范。
- `assets/themes/`：5 套经过实战视觉验收的高审美主题令牌：
  - `editorial-paper.css`（报刊纸质社论风）
  - `swiss-ink.css`（瑞士网格冷峻风）
  - `midnight-slate.css`（深岩极客暗色风）
  - `gallery-minimal.css`（画廊极简风）
  - `warm-editorial-tri.css`（暖纸三色手绘弧线风，适合小红书干货轮播）
- `assets/templates/deck-shell.html`：支持 5 种母版（`cover` / `insight` / `checklist` / `comparison` / `split-visual`）× 3 种画幅（`3:4` / `16:9` / `1:1`）的自适应渲染母版。
- `scripts/extract_palette.py`：Python + Pillow 确定性参考图测色与 WCAG AA 对比度计算脚本。
- `scripts/render_cards.mjs`：Playwright 2x 高清渲染器 + 6 规则 DOM 质检脚本（溢出、边沿裁切、最小字号、坏图、中文负字距告警、空卡拦截）。

## 2. 环境准备（本机执行一次）

- **参考图提色脚本**（Python）：
  ```bash
  pip install pillow
  ```
- **高清渲染与 DOM 质检**（Node.js + Playwright）：
  ```bash
  npm install -D playwright
  npx playwright install chromium
  ```

## 3. 日常使用方式

### 场景 A：你有 1–2 张喜欢的参考图，想借鉴风格做图文
直接把参考图路径和粗略内容发给 AI：
> 用 `editorial-card-studio` 参考 `/path/to/ref.png` 的视觉风格，先提取 `DESIGN.md` 和 `tokens.css`，再把下面这篇观点做成 4 张 3:4 小红书图文并渲染自检。

之后如果想微调风格（例如「底色再冷一点」「主色换深绿」「标题换黑体」），AI 只改 `tokens.css`，绝不破坏母版结构。

### 场景 B：你只有粗略想法，直接套预设主题出图
> 用 `editorial-card-studio` 的 `editorial-paper` 主题，把这段笔记做成 5 张 3:4 图文（封面 + 观点卡 + 清单卡 + 对比卡），导出高清 PNG 并做视觉自检。

### 本地手动测试示例
```bash
node editorial-card-studio/scripts/render_cards.mjs \
  --deck editorial-card-studio/assets/templates/sample-deck.json \
  --theme editorial-card-studio/assets/themes/editorial-paper.css \
  --out /tmp/editorial-demo-out
```
