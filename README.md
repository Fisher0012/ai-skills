# AI-Skills

Fisher 的个人 AI Skills 资产库与技能工程经验沉淀仓库，遵循 v3.0 跨 AI（Gemini + Antigravity）Git 治理体系。

## 已沉淀技能清单

### 1. RS 套件（需求定名与深度打磨）
- [`reframe`](reframe/SKILL.md)：将模糊、口语化的任务描述重构为精准领域术语，跨界借鉴相邻领域并重写需求（只定名不执行）。
- [`sharpen`](sharpen/SKILL.md)：在不扩大范围的前提下挖深已明确的任务，补齐专家步骤、一手材料与客观验收标准（只重写 Prompt 不执行）。

### 2. 全局上下文管理机制（v3.0）
- [`git-project-governance`](git-project-governance/SKILL.md)：跨 Gemini 与 Antigravity 的防漂移 Git 治理体系，含确定性校验脚本 [`scripts/context_guard.py`](git-project-governance/scripts/context_guard.py)。
- [`resume`](resume/SKILL.md)：新窗口或跨工具接力时同步仓库、按渐进式披露读取上下文并输出对齐简报。
- [`save`](save/SKILL.md)：窗口封箱时高保真压缩状态、运行防呆校验并通过 `LocalGitHubQueue` 推送检查点。

## 日常协作约定

- 所有改动通过 `git-project-governance/scripts/context_guard.py` 校验后再推送。
- 详细规则见 [`AGENTS.md`](AGENTS.md)，当前状态见 [`context/CURRENT_STATE.md`](context/CURRENT_STATE.md)。
