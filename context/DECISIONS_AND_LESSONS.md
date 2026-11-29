# DECISIONS_AND_LESSONS.md

仅追加（Append-only）。被替代的规则标记 `[DEPRECATED]`，不直接删除。

## ADR-001: 仓库命名、可见性与技能目录布局（2026-11-29）

- **Status**: Active
- **Decision**:
  1. 在 GitHub `Fisher0012` 名下创建私有仓库 `Fisher0012/ai-skills`，绑定本地目录 `/Users/donnie/Desktop/AI-Skills`。
  2. 采用根目录平铺 `<skill-name>/SKILL.md` 结构（保留既有 `git-project-governance/`、`resume/`、`save/` 路径），并将 Gemini 技能库中的 `reframe` 与 `sharpen` 同步补齐到同级目录。
  3. 本仓库自身严格遵循 v3.0 治理结构（`AGENTS.md`、`CLAUDE.md`、`context/*`、`.githooks/pre-commit`）。
- **Rationale**:
  - 与其他窗口已生成的本地路径 `/Users/donnie/Desktop/AI-Skills/<skill-name>/` 完全兼容，避免路径漂移或脚本失效。
  - 私有仓库符合 Fisher 既有个人资产库默认安全策略，后续可按需开源单个技能。
  - 技能仓库自身践行 v3.0 治理，可作为跨窗口技能维护的「样板间」。
- **Explicitly Rejected Alternatives**:
  - 建为公开仓库（Public）：未确认是否包含个人工作流或内部路径前默认私有更安全。
  - 迁入 `skills/<skill-name>/` 二级目录：会打断其他窗口已沉淀的根目录路径，且增加维护层级，当前规模下收益不足。

## ADR-002: 面向人的安装/使用手册与 AI 执行指令分离存放（2026-11-29）

- **Status**: Active
- **Decision**:
  - 保持各 `<skill-name>/SKILL.md` 精简，仅保留 AI 执行所需的触发条件、步骤与 Gotchas。
  - 将面向人的安装指南、套件协同规则、示例与避坑手册统一放在根目录 `README.md` 与 `docs/<SUITE>-GUIDE.md`（首期落地 `docs/RS-GUIDE.md` 与 `docs/CONTEXT-GOVERNANCE-GUIDE.md`）。
- **Rationale**:
  - `SKILL.md` 在每次技能触发时会被完整加载进 AI 上下文；把人类安装教程塞进 `SKILL.md` 会浪费 token 预算并稀释指令信噪比。
  - 按套件集中成独立手册更便于解释多技能组合工作流（如 `reframe -> sharpen`、`resume -> 盘中治理 -> save`）。
- **Explicitly Rejected Alternatives**:
  - 把安装教程和示例直接写进每个 `SKILL.md`：会显著膨胀运行时上下文，且同一套件内的多技能会出现重复说明。
