# CURRENT_STATE.md

- **Last Updated**: 2026-12-07 16:50 +08:00
- **Active Stage Gate**: Stage 2 — 持续迭代与个人高频核心技能沉淀
- **Repository**: `https://github.com/Fisher0012/ai-skills` (public, `main`, MIT License)
- **Local Path**: `<local ai-skills clone>`

## 当前已入库技能（12 个）与配套手册

| 套件 | 技能名 | 入口文件 | 面向人的安装与使用手册 / 说明 |
| :--- | :--- | :--- | :--- |
| RS 套件 | `reframe` | `reframe/SKILL.md` | `docs/RS-GUIDE.md` |
| RS 套件 | `sharpen` | `sharpen/SKILL.md` | `docs/RS-GUIDE.md` |
| 全局上下文管理 | `git-project-governance` | `git-project-governance/SKILL.md` + `scripts/context_guard.py` | `docs/CONTEXT-GOVERNANCE-GUIDE.md` |
| 全局上下文管理 | `resume` | `resume/SKILL.md` | `docs/CONTEXT-GOVERNANCE-GUIDE.md` |
| 全局上下文管理 | `save` | `save/SKILL.md` | `docs/CONTEXT-GOVERNANCE-GUIDE.md` |
| Google DemoLab | `deep-research` | `deep-research/SKILL.md` | 已同步安装至 Gemini 全局；Antigravity / BOT 通用 |
| Google DemoLab | `gemini-frontend-design` | `gemini-frontend-design/SKILL.md` | 仅建议装在跑 Gemini 的 Antigravity / BOT 专属目录 |
| 自研图文系统 | `editorial-card-studio` | `editorial-card-studio/SKILL.md` + `scripts/` + `assets/` | `docs/EDITORIAL-CARD-STUDIO-GUIDE.md`（`/ed`） |
| 自研对抗审查 | `adversarial-audit` | `adversarial-audit/SKILL.md` | `docs/ADVERSARIAL-AUDIT-GUIDE.md`（`/audit` & `/audit deep`） |
| 自研闭环测试 | `product-qa-loop` | `product-qa-loop/SKILL.md` | `docs/PRODUCT-QA-LOOP-GUIDE.md`（`/test` & `/test report`） |
| 自研视频体检 | `programmatic-video-qa` | `programmatic-video-qa/SKILL.md` + `scripts/` + `references/` | `docs/PROGRAMMATIC-VIDEO-QA-GUIDE.md`（`/vqa` v1.1） |
| 自研小红书体检 | `xhs-note-qa` | `xhs-note-qa/SKILL.md` + `scripts/` + `references/` | `docs/XHS-NOTE-QA-GUIDE.md`（`/xhs` / `/xhs report` / `/xhs review`） |

## 工具分工（含 ADR-009 边界）

- **`[Gemini]`**：技能构思、创建/更新、与内置 Gemini Skills 双向同步、方案对抗审查（`/audit`）、逻辑/静态与沙盒可运行测试（`/test`）、复盘沉淀与 `LocalGitHubQueue` 推送。
- **`[Antigravity]`**：重度依赖本机完整浏览器/Chrome 内核的任务（如 Remotion 60fps 推广视频从零端到端制作与抽帧调优）、复杂本地自动化测试与跨文件工程重构（直接从头交付，避免 Gemini 沙盒盲写半成品跨端接盘）。

## 当前阻塞项

- 无阻塞项。

## 下一步 P0

1. 收集 `/audit`、`/test`、`/ed` 以及 Antigravity 从零制作推广视频的实战反馈，按需微调对应技能护栏。
2. 确认是否将其他既有个人技能（如 `idol-aesthetic-video-edit`）一并归档进本仓库（`SKILL-006`）。
