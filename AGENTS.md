# AGENTS.md — AI-Skills 跨 AI 协作与治理入口

本仓库（`Fisher0012/ai-skills`）是 Fisher 个人 **AI Skills 资产库与技能工程经验沉淀中心** 的唯一事实来源（Single Source of Truth），面向 Gemini 与 Antigravity 协同维护。

## 1. 启动阅读顺序（Progressive Disclosure）

进入本仓库后，优先读取以下 Tier 1 文件：
1. `AGENTS.md`（本文件，硬上限 ≤ 150 行，超过 130 行即精简）
2. `context/CURRENT_STATE.md`（硬上限 ≤ 120 行）
3. `context/TASKS.json`（结构化任务与验证记录）
4. `context/DECISIONS_AND_LESSONS.md`（只读有效条目，跳过 `[DEPRECATED]`）
5. `context/SESSION_LOG.md`（仅读最近 3–5 条，硬上限 ≤ 200 行 / 15 条）

## 2. 仓库目录结构

- `<skill-name>/SKILL.md`：每个独立技能的根目录（可附带 `scripts/`、`references/`、`assets/`）。
  - **RS 需求定名与深化套件**：`reframe/`、`sharpen/`
  - **全局上下文管理机制套件（v3.0）**：`git-project-governance/`（含 `scripts/context_guard.py`）、`resume/`、`save/`
- `docs/`（按需创建）：技能设计方法论、复盘笔记、评测基准与复用模式。
- `context/`：v3.0 跨 AI 记忆与防漂移状态文件。
- `.githooks/pre-commit`：本地确定性防呆钩子。

## 3. 确定性校验命令（提交前必跑）

```bash
python3 /Users/donnie/Desktop/AI-Skills/git-project-governance/scripts/context_guard.py /Users/donnie/Desktop/AI-Skills
```

- 校验内容：行预算、`TASKS.json` schema 与 `done` 项的 `verified_at`、敏感信息/密钥/大于 10MB 文件拦截、以及改动业务文件时同步更新 `context/`。
- 如同时在 Gemini 内置 Skills 中修改技能，须保持 **Git 仓库 `<skill-name>/SKILL.md` 与 Gemini 用户技能库双向同步**。

## 4. 权限边界（Permissions Boundary）

- **Freely Do（可直接执行）**：新建或迭代草稿技能文档、同步更新 `context/*`、运行 `context_guard.py`、通过 `LocalGitHubQueue` 执行 `git_sync` 与常规 `git_commit_push`。
- **Ask First（先确认再执行）**：更改仓库公开/私有属性、重命名或删除已有技能、将外部第三方技能导入并覆盖本地同名技能、在 Gemini 侧批量覆盖已有技能。
- **Never Do（红线禁止）**：`git push --force`、删除或重命名远程仓库、提交 `.env` / 密钥 / Cookie / 大于 10MB 的二进制文件、未验证即把任务标为 `done`。

## 5. 反漂移纪律（v3.0）

- **实时 ADR**：锁定新的技能规范或结构决策时，当轮立即追加 mini-ADR 到 `context/DECISIONS_AND_LESSONS.md`（含明确否决的备选方案），不拖到 `/save`。
- **实时 Reflexion**：用户指出技能触发偏差、格式错误或漏同步时，当轮立即追加 Reflexion 并在高频踩坑时晋升为本文件红线。
- **窗口交接**：结束窗口用 `/save`，新窗口接力用 `/resume`。
