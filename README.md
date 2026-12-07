# AI-Skills

> **别再咔咔收藏 Skill 了，先定位痛点，再针对改造。**

这是 `Fisher0012` 在真实内容创作与产品开发项目中沉淀的开源 **AI Skills 工具库**（MIT 协议），面向 Gemini、Antigravity、Claude Code、Cursor 等主流 AI 工具通用。建议先定位你当前最繁琐的 1–2 个环节，挑对应技能安装试跑，再按自己的工作流微调。

## 已沉淀技能清单

### 1. RS 套件（需求定名与深度打磨）
- [`reframe`](reframe/SKILL.md)：将模糊、口语化的任务描述重构为精准领域术语，跨界借鉴相邻领域并重写需求（只定名不执行）。
- [`sharpen`](sharpen/SKILL.md)：在不扩大范围的前提下挖深已明确的任务，补齐专家步骤、一手材料与客观验收标准（只重写 Prompt 不执行）。
- **安装与使用手册**：[`docs/RS-GUIDE.md`](docs/RS-GUIDE.md)

### 2. 全局上下文管理机制（v3.0）
- [`git-project-governance`](git-project-governance/SKILL.md)：跨 Gemini 与 Antigravity 的防漂移 Git 治理体系，含确定性校验脚本 [`scripts/context_guard.py`](git-project-governance/scripts/context_guard.py)。
- [`resume`](resume/SKILL.md)：新窗口或跨工具接力时同步仓库、按渐进式披露读取上下文并输出对齐简报。
- [`save`](save/SKILL.md)：窗口封箱时高保真压缩状态、运行防呆校验并通过 `LocalGitHubQueue` 推送检查点。
- **安装与使用手册**：[`docs/CONTEXT-GOVERNANCE-GUIDE.md`](docs/CONTEXT-GOVERNANCE-GUIDE.md)

### 3. Google DemoLab 官方精选技能（外部引入，Apache-2.0）
- [`deep-research`](deep-research/SKILL.md)：21 行极简多 Agent 并行深度调研指南（3–5 路子 Agent、单路 8–12 次搜索预算、防拖尾卡死、一手信源与 `Unresolved` 未决段）。来源：[google-gemini/demolab](https://github.com/google-gemini/demolab/blob/main/skills/deep-research/SKILL.md)。
- [`gemini-frontend-design`](gemini-frontend-design/SKILL.md)：245 行面向 Gemini 4 审美纠偏的反 AI 味前端设计规范（首屏形态、色彩字体约束、反模式清单与桌面/移动端实图自检；建议仅装在跑 Gemini 模型的 Antigravity 中）。来源：[google-gemini/demolab](https://github.com/google-gemini/demolab/blob/main/skills/gemini-frontend-design/SKILL.md)。

### 4. 自研图文设计系统（Design-System-Driven）
- [`editorial-card-studio`](editorial-card-studio/SKILL.md)：面向个人多项目内容生产的双轨图文技能（Track A：编程式多卡排版 + Track B：两阶段高定封面/海报合成）。支持参考图逆向提色与 `DESIGN.md` / `tokens.css` 风格微调、5 套实战验证主题（含 `warm-editorial-tri` 暖纸三色手绘弧线风）、5 种模块化网格母版 × 3 种画幅（`3:4` / `16:9` / `1:1`）、严格中文 CJK 排版与避头标点护栏，以及 DOM 质检与视觉自检闭环。
- **安装与使用手册**：[`docs/EDITORIAL-CARD-STUDIO-GUIDE.md`](docs/EDITORIAL-CARD-STUDIO-GUIDE.md)

### 5. 自研通用项目对抗审查技能（`/audit`）
- [`adversarial-audit`](adversarial-audit/SKILL.md)：跨行业、跨类型的通用项目方案对抗审查技能（商业/非商业、简单/复杂通用）。采用「两阶段交互（Stage 1 先用 3–5 个犀利问题对齐真实意图与双方共同盲区 -> Stage 2 输出只读对抗诊断报告 + 拍板决策清单）」+「双档位（`/audit` 单脑多视角快审、`/audit deep` 4 路独立子 Agent 红队互搏 + 主裁判定级）」，内置 Tiger/Elephant 风险分级、过度设计砍项与最小证伪验证门禁。
- **安装与使用手册**：[`docs/ADVERSARIAL-AUDIT-GUIDE.md`](docs/ADVERSARIAL-AUDIT-GUIDE.md)

### 6. 自研跨端闭环测试技能（`/test`）
- [`product-qa-loop`](product-qa-loop/SKILL.md)：面向 Web、微信小程序、手机 App 与 API/CLI 的通用闭环测试技能。默认省心闭环模式（`/test`）：8 维基础质量矩阵 + 平台专项排雷 + 自动修复 P0/P1 + 强制复测与冒烟回归（最多 2 轮封顶）+ 历史踩坑记忆 + 3 分钟人工/真机抽检清单；支持 `/test report` 只读报告模式。
- **安装与使用手册**：[`docs/PRODUCT-QA-LOOP-GUIDE.md`](docs/PRODUCT-QA-LOOP-GUIDE.md)

### 7. 自研 AI 编程视频全链路体检与返修技能（`/vqa`）
- [`programmatic-video-qa`](programmatic-video-qa/SKILL.md)：面向代码渲染推广视频 / 产品演示视频（Remotion、HTML/Canvas、Python+FFmpeg+TTS）的双模声画体检与闭环优化技能。支持拍前样片拆骨立规矩（`/vqa spec`）与拍后声画体检自动返修重渲（`/vqa`，内置 `inspect_video.py` 响度/静音/抽帧检测、修补 vs 重构骨架门禁、大白话反馈翻译器、好镜头防倒退锁 `Scene Lock`、2 轮上限熔断与换件升级、以及 `/vqa lock` 母版 DNA 固化）。
- **安装与使用手册**：[`docs/PROGRAMMATIC-VIDEO-QA-GUIDE.md`](docs/PROGRAMMATIC-VIDEO-QA-GUIDE.md)

### 8. 自研小红书图文笔记全检与闭环精修技能（`/xhs`）
- [`xhs-note-qa`](xhs-note-qa/SKILL.md)：面向小红书代码/HTML/脚本批量出图项目的图文全检与闭环精修技能（与 `/ed` 形成「生产 → 体检精修」衔接）。内置零依赖预检脚本 [`scripts/audit_xhs_note.py`](xhs-note-qa/scripts/audit_xhs_note.py)（标题 20 字/正文/标签/画幅分辨率/违禁词/AI 味初筛）+ 三大维度多模态逐页看图体检（视觉与版式安全区、文案点击欲与搜索 SEO、合规与口径一致），默认闭环直接修文案并改代码重渲复检（2 轮上限 + 好页防倒退锁 `Card Lock` + 项目级 `xhs-qa-rules.md` 错题本）；支持 `/xhs report` 只读报告与 `/xhs review` 发后数据复盘。
- **安装与使用手册**：[`docs/XHS-NOTE-QA-GUIDE.md`](docs/XHS-NOTE-QA-GUIDE.md)

## 快速安装指南

### 方式 A：在 Gemini / Antigravity 中导入技能
1. 将本仓库克隆到本地，通过 **Skills Manager** 上传你需要的单个技能文件夹（如 `xhs-note-qa/`、`editorial-card-studio/`、`reframe/`、`sharpen/`、`adversarial-audit/`、`product-qa-loop/`、`programmatic-video-qa/`）。
2. 每个技能文件夹均以 `SKILL.md` 为入口；若包含附属脚本（如 `scripts/`、`references/`、`assets/`），请将整个文件夹一起导入。
3. 也可以在对话中连接本地仓库目录，让 AI 读取对应 `<skill-name>/SKILL.md` 安装。

### 方式 B：在 Claude Code / Cursor / Codex / Windsurf 中使用
- 将本仓库克隆到本地工作目录，把需要的 `<skill-name>/` 目录复制到对应工具的技能目录，或在对话中直接引用 `<skill-name>/SKILL.md`。
- 若启用全局上下文管理机制，在目标项目根目录执行一次部署（详见 [`docs/CONTEXT-GOVERNANCE-GUIDE.md`](docs/CONTEXT-GOVERNANCE-GUIDE.md)），让 `CLAUDE.md`（`@AGENTS.md`）自动生效。

### 推荐用法：先定位痛点，再按需改造
- 不需要一次全装！先看下方速查表，挑你当前最痛的 1–2 个技能试跑。
- 结合自己的业务微调 `SKILL.md`，并善用错题本（`qa-regression.md`、`xhs-qa-rules.md`、`video-style-dna.json`）越用越顺手。

## 速查：什么时候用哪个技能？

| 你现在的状态 | 应该输入什么 | 预期结果 |
| :--- | :--- | :--- |
| 想要某个效果，但叫不出专业词 | `/reframe` + 口语描述 / 相关文件 | 输出 8–12 个专家术语、跨界参考与重写版需求（**不直接干活**） |
| 目标已经清楚，但想拉高到专家级标准 | `/sharpen` + 任务描述 | 输出专家补充步骤、一手材料、方法工具与客观验收版 Prompt（**不直接干活**） |
| 开新窗口或切工具继续做旧项目 | `/resume <项目或仓库名>` | 自动拉取最新 Git 状态，返回 ≤ 5 行对齐简报 |
| 准备关窗口或切换工具前保存进度 | `/save` 或 `封箱` | 压缩上下文、跑防呆校验并推送检查点，返回 Commit SHA |
| 做小红书图文、高定封面或参考图换肤 | `/ed` + 大白话需求 / 参考图 | 立即触发 `editorial-card-studio` 走双轨出图与视觉自检 |
| 已有成型项目方案，上线前做对抗审查与扫盲区 | `/audit` 或 `/audit deep` + 方案 | 先用 3–5 个问题对齐意图与盲区，再输出只读诊断报告 + 拍板决策清单 |
| 产品迭代完一版，全面排雷并自动修完复测 | `/test`（或 `/test report`） | 8 维基础质量 + 平台适配闭环测试（最多 2 轮），交干净版本与 3 分钟抽检清单 |
| 拍前拆解参考视频立规矩，或出片后声画体检自动返修 | `/vqa spec` 或 `/vqa` + 大白话感受 | 拍前输出硬性分镜规格书；拍后自动测声画、修代码重渲（带防倒退锁与换件熔断），满意后 `/vqa lock` 固化母版 |
| 小红书图文发前全检纠错、自动修图改文案，或发后复盘 | `/xhs`（或 `/xhs report` / `/xhs review`） | 脚本初筛 + 逐页看图三维度体检，闭环修文案并改代码重渲复检（带防倒退锁与 `xhs-qa-rules.md` 错题本） |

## 开源协议与维护约定

- 本仓库自研技能与文档采用 [MIT License](LICENSE) 开源，欢迎自由下载、二次改造并用于个人或商业项目；`deep-research/` 与 `gemini-frontend-design/` 来源于 [`google-gemini/demolab`](https://github.com/google-gemini/demolab)，保留原 Apache-2.0 协议与来源声明。
- `SKILL.md` 保持精简，只放给 AI 执行的核心规则；面向人的安装教程与使用示例统一放在 `README.md` 与 `docs/`。
- 所有改动通过 `git-project-governance/scripts/context_guard.py` 校验后再推送，仓库治理规则见 [`AGENTS.md`](AGENTS.md)。
