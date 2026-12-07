# CURRENT_STATE.md

- **Last Updated**: 2026-12-07 09:05 +09:00
- **Active Stage Gate**: Stage 2 — 持续迭代与个人高频核心技能沉淀
- **Repository**: `https://github.com/Fisher0012/ai-skills` (private, `main`)
- **Local Path**: `/Users/donnie/Desktop/AI-Skills`

## 当前已入库技能（11 个）与配套手册

| 套件 | 技能名 | 入口文件 | 面向人的安装与使用手册 / 说明 |
| :--- | :--- | :--- | :--- |
| RS 套件 | `reframe` | `reframe/SKILL.md` | `docs/RS-GUIDE.md` |
| RS 套件 | `sharpen` | `sharpen/SKILL.md` | `docs/RS-GUIDE.md` |
| 全局上下文管理 | `git-project-governance` | `git-project-governance/SKILL.md` + `scripts/context_guard.py` | `docs/CONTEXT-GOVERNANCE-GUIDE.md` |
| 全局上下文管理 | `resume` | `resume/SKILL.md` | `docs/CONTEXT-GOVERNANCE-GUIDE.md` |
| 全局上下文管理 | `save` | `save/SKILL.md` | `docs/CONTEXT-GOVERNANCE-GUIDE.md` |
| Google DemoLab | `deep-research` | `deep-research/SKILL.md` | 已同步安装至 Gemini 全局；Antigravity / BOT 通用 |
| Google DemoLab | `gemini-frontend-design` | `gemini-frontend-design/SKILL.md` | 仅建议装在跑 Gemini 的 Antigravity / BOT 专属目录 |
| 自研图文系统 | `editorial-card-studio` | `editorial-card-studio/SKILL.md` + `scripts/` + `assets/` | `docs/EDITORIAL-CARD-STUDIO-GUIDE.md` |
| 自研对抗审查 | `adversarial-audit` | `adversarial-audit/SKILL.md` | `docs/ADVERSARIAL-AUDIT-GUIDE.md`（`/audit` & `/audit deep`） |
| 自研闭环测试 | `product-qa-loop` | `product-qa-loop/SKILL.md` | `docs/PRODUCT-QA-LOOP-GUIDE.md`（`/test` & `/test report`） |
| 自研视频体检 | `programmatic-video-qa` | `programmatic-video-qa/SKILL.md` + `scripts/` + `references/` | `docs/PROGRAMMATIC-VIDEO-QA-GUIDE.md`（`/vqa` / `spec` / `report` / `lock`） |

## 工具分工

- **`[Gemini]`**：技能构思、创建/更新、与内置 Gemini Skills 双向同步、复盘经验沉淀、通过 `LocalGitHubQueue` 提交推送。
- **`[Antigravity]`**：涉及复杂本地脚本开发、自动化测试套件或批量结构重构时接力协作。

## 当前阻塞项

- 无阻塞项。

## 下一步 P0

1. 确认是否将其他既有个人技能（如 `idol-aesthetic-video-edit`）一并归档进本仓库。
2. 建立 `docs/` 技能编写最佳实践与常见踩坑手册（按后续实战经验逐步沉淀）。
