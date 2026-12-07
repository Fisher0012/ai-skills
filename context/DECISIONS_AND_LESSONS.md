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

## ADR-003: 引入外部 DemoLab 技能并按模型特性分级安装（2026-11-30）

- **Status**: Active
- **Decision**:
  1. 将 `google-gemini/demolab` 的 `deep-research` 与 `gemini-frontend-design` 完整归档至本仓库（保留 Apache-2.0 协议与上游来源链接）。
  2. `deep-research`（21 行，模型中立）安装至 Gemini 全局，并开放给 Antigravity 与 BOT 通用安装。
  3. `gemini-frontend-design`（245 行，专治 Gemini 4 审美惯性）不装入通用 `~/.agents/skills/`，仅建议装在跑 Gemini 模型的 Antigravity / BOT 专属技能目录。
- **Rationale**:
  - 统一由 `Fisher0012/ai-skills` 作为唯一资产库维护，避免多端版本漂移；按模型特性隔离前端设计技能可避免对 Claude/Codex 等非 Gemini 模型产生过度纠偏与上下文膨胀。
- **Explicitly Rejected Alternatives**:
  - 将两个技能无差别装入 `~/.agents/skills/` 通用目录：会导致非 Gemini 模型的每次前端任务加载 15.6 KB 针对性规则，性价比低。

## ADR-004: 自研个人干净版权图文技能 `editorial-card-studio`（2026-11-30）

- **Status**: Active
- **Decision**:
  - 自建 `editorial-card-studio/` 多文件技能，采用「`DESIGN.md` + `tokens.css`（风格层）+ `deck-shell.html`（5 母版 × 3 画幅）+ `deck.json`（内容层）+ Playwright 6 规则 DOM 质检 + `extract_palette.py` 参考图测色」架构。
- **Rationale**:
  - 彻底解决纯文生图中文错字与不可微调痛点，补齐开源社区缺少的「静态参考图 → 中文卡片 Token」闭环，同时保持个人干净版权（避免 AGPL-3.0 协议对未来商业化/工具站的限制）。
- **Explicitly Rejected Alternatives**:
  - 直接二次打包 `guizang-social-card-skill`：受 AGPL-3.0 协议传染限制且缺少参考图提取 Token 能力。
  - 依赖 Satori 作为主力引擎：Satori 需手动传字体 Buffer 且内联高亮会导致 `lineClamp` 失效，个人 Mac 工作流下 Playwright 的中文排版与 DOM 质检闭环更稳。

## ADR-005 & Reflexion-001: `editorial-card-studio` v1.1 双轨制升级与 4 条视觉自检红线（2026-11-30）

- **Status**: Active
- **Decision**:
  1. 将 `editorial-card-studio` 升级为双轨制：**Track A（编程式 HTML/CSS/Pillow 多卡排版）**负责长中文轮播、对比表与一键换肤；**Track B（两阶段高定封面/海报合成）**先出严格无文字的 3D/拼贴/摄影主视觉，再叠加高对比度艺术指导排版，解决纯文字卡「安全但不够惊艳」的视觉上限问题。
  2. 将实战验收通过的暖纸三色手绘弧线风格收编为第 5 套内置主题 `assets/themes/warm-editorial-tri.css`，并将本地测试图目录 `demos/` 加入 `.gitignore` 保持仓库轻量。
- **Reflexion（实战目检暴露并已修复的 4 类问题）**:
  - **中英文混排拆词**：`tokens.css` 曾被按字符拆成 `token` + `s.css` → 已改为英文/代码 token 整体断词规则。
  - **中文避头标点违例**：1:1 金句卡正文次行行首出现逗号 → 已写入 `design-system-and-cjk.md` 强制避头标点。
  - **中文粗体过度描边发糊**：人工描边 `>0.5px` 导致密笔画汉字糊成一团 → 锁死 ≤0.5px 或直接使用原生 `Hiragino Sans GB W6`。
  - **暗色模式细线过亮**：Pillow 直接绘 RGBA 细线导致暗底边框发白 → 改用预混合深灰 RGB（`#303640`）。
- **Explicitly Rejected Alternatives**:
  - 将 `demos/` 下十几张测试 PNG 一并提交进 Git 仓库：徒增仓库体积，改为本地保留、`demos/` 写入 `.gitignore`。

## ADR-006: 自研跨领域通用项目对抗审查技能 `adversarial-audit`（2026-12-03）

- **Status**: Active
- **Decision**:
  1. 自建 `adversarial-audit/SKILL.md`（快捷触发 `/audit` 与 `/audit deep`），定位为「已成型项目方案的上线前对抗审查官」，与 `/reframe`、`/sharpen` 形成清晰的开局流水线边界。
  2. 采用**两阶段交互**：Stage 1 先做 1–2 句 Mirror Check（反照原方案实际在优化什么）并用 3–5 个犀利问题对齐真实意图与双方共同盲区；Stage 2 再基于对齐后的前提做深度审查。
  3. 采用**双档位执行**：默认 `/audit` 在当前上下文跑 4 个对立视角快审；重大项目用 `/audit deep` 拉起 4 个独立子 Agent 背靠背审查后由主裁判去重定级。
  4. 强制**严格只读交付**：只输出 6 段式「对抗诊断报告 + 拍板决策清单（D1–D6）」，不自动改写原方案文件；引入 Tiger/Elephant/P1 分级与最小证伪验证门禁表，过滤无证据的 Paper Tigers。
- **Rationale**:
  - 开源对抗审查技能（如 `adversarial-review`、`agent-review-panel`）多偏纯软件工程且直接一步输出挑刺，无法解决用户与起草 Agent 之间的「双向意图偏差与共同盲区」痛点。
- **Explicitly Rejected Alternatives**:
  - 直接搬运开源 `the-fool` 或 `agent-review-panel`：前者缺少两阶段意图对齐与决策闭环，后者偏重代码审查且默认多 Agent 过重，不适合跨行业高频日常使用。
  - 在审查末尾顺手重写完整 V2 方案：容易在用户尚未拍板前擅自改偏方向，改为输出二选一/A-B 决策清单，由用户拍板后再交回原 Agent 改稿。

## ADR-007: 自研跨端通用闭环测试技能 `product-qa-loop`（2026-12-04）

- **Status**: Active
- **Decision**:
  1. 自建 `product-qa-loop/SKILL.md`（主触发 `/test`，只读模式 `/test report`），采用「底线锁死（8 维基础质量 + 无证据不通过标签）+ 手段放开（探索性挑刺 + 按平台动态适配）」架构。
  2. 默认走用户拍板的「省心闭环模式」：Full Pass -> 自动修 P0/P1 -> 定向复测 + 冒烟回归，强制 **2 轮封顶断路器** 防无限空转，并沉淀 `qa-regression.md` 历史踩坑记忆。
  3. 针对微信小程序等封闭生态内置专属排雷清单（`onLoad/onShow`、`setData`、`hideLoading` 泄漏、胶囊/安全区遮挡、授权拒绝等），严禁拿静态代码脑补冒充实测，输出 ≤5 条「3 分钟人工/真机抽检清单」。
- **Rationale**:
  - 开源测试技能（如 `anthropics/skills/webapp-testing`）多绑定单一 Web Playwright 栈，缺少跨端（尤其是微信小程序）适配、缺少「修完强制复测+冒烟回归」的闭环防线与历史回归记忆。
- **Explicitly Rejected Alternatives**:
  - 把 Skill 写成几百条死板 Checklist：会限制大模型探索性测试能力，且换到小程序/App 场景直接失效。
  - 允许无上限自动修 Bug：容易在环境或设计根因上无限循环浪费时间，改为 2 轮封顶后直接升级上报。

## ADR-008: 自研 AI 编程视频声画体检与多轮收敛技能 `programmatic-video-qa`（2026-12-06）

- **Status**: Active
- **Decision**:
  1. 自建多文件技能 `programmatic-video-qa/`（主触发 `/vqa`，辅以拍前立规矩 `/vqa spec`、只读工单 `/vqa report`、母版锁库 `/vqa lock`），专治代码渲染视频（Remotion / HTML+Canvas / Python+FFmpeg+TTS）沦为「会动的网页 PPT」的复合通病。
  2. 配备零第三方依赖的确定性音视频检测脚本 `scripts/inspect_video.py`（基于 `ffprobe`/`ffmpeg` 检测画幅比、平均/峰值分贝、静音死气率并自动按间隔抽帧）与 `references/craft-and-translation-matrix.md`（7 条反 PPT 铁律 + 大白话反馈到工程参数的映射矩阵）。
  3. 针对视频与软件 QA 的本质差异，在 `/test` 闭环基础上升级 **4 层多轮收敛机制**：① **修补 vs 重构门禁**（拦截 `16:9` 硬塞 `9:16` 套娃等骨架硬伤，禁止在烂骨架上刷漆）；② **大白话翻译器 + 好镜头防倒退锁（`Scene Lock`）**（二轮迭代只重渲被点名镜头/音轨，保护已满意段落）；③ **2 轮封顶熔断 + 外部素材/TTS 换件升级**（区分代码可改项与免费 TTS/缺 SFX 等物理上限）；④ **`video-style-dna.json` 母版基因沉淀**。
- **Rationale**:
  - 现有开源视频技能（`claude-remotion-skill`、`video-explainer`、`remotion-video-director`）分别只覆盖纯动效曲线、自有引擎渲染或开拍前分镜，缺乏「参考样片拆骨 + 声画双模态体检 + 大白话反馈防倒退多轮收敛」的完整闭环。
- **Explicitly Rejected Alternatives**:
  - 直接照搬软件 `/test` 的纯修补循环：遇到竖屏套娃横屏或机械裸播 TTS 时，单纯微调 CSS 字号跑十轮也达不到样片质感，必须引入骨架重排门禁与素材换件熔断。

## Reflexion-002: `programmatic-video-qa` v1.1 将「三大零件检查」从第 3 层前置为 Step 0 硬停机门禁（2026-12-07）

- **Status**: Active
- **Root Cause**: v1.0 把「换零件（引擎受限退化为 Pillow 拼图、用代码画假界面框、用免费机械 TTS 与 FFmpeg 正弦波合成假音效）」放在第 3 层兜底，导致目标窗口 Agent 在底层零件残缺的沙盒里强行硬凑镜头推拉和音效，产出的成片反而比第一版更劣质。
- **Fix**: 立即将 `programmatic-video-qa` 升级为 **v1.1**，把三大零件门禁（**Engine Gate** 禁 Pillow 静态拼图冒充动效、**Real UI Gate** 禁代码手绘假软件框、**Real Audio & SFX Gate** 禁 FFmpeg `sine`/`aevalsrc` 电子嘟嘟声冒充音效）前置为 **Step 0 Fail-Closed 硬门槛**；任一门禁不过立即停机报缺件或生成工程包交接 Antigravity，绝不强行凑合出片。

## ADR-009: 依赖本机浏览器内核（Remotion/Chrome）的视频制作直接由 Antigravity 从零端到端执行（2026-12-07）

- **Status**: Active
- **Decision**:
  - 凡重度依赖本机 `/Applications/Google Chrome.app` 无头渲染与实时画面反馈的编程式视频制作任务（如 Remotion 推广视频），直接将参考样片与精简核心约束交给 **Antigravity** 从零端到端设计、渲染并自检出片，不在 Gemini 受限沙盒内盲写工程代码再半路转交。
- **Rationale**:
  - Gemini 桌面沙盒拦截本机 Chrome 启动权限，无法看到实际渲染帧；在沙盒中盲写几百行 Remotion 再跨工具交接，既增加链路复杂度又限制接盘模型自由发挥。
- **Explicitly Rejected Alternatives**:
  - 由 Gemini 沙盒盲写完整 Remotion 代码推 GitHub 后再让 Antigravity 半路接盘调优：链路繁琐且容易引入未经实测的二手包袱。

## ADR-010: 自研小红书图文全检与闭环精修技能 `xhs-note-qa`（2026-12-07）

- **Status**: Active
- **Decision**:
  1. 自建多文件技能 `xhs-note-qa/`（主触发 `/xhs`，辅以 `/xhs report` 只读报告与 `/xhs review` 发后数据复盘），与既有 `editorial-card-studio`（`/ed`）形成「生产 → 体检精修」分工边界。
  2. 采用「零依赖确定性预检脚本 `scripts/audit_xhs_note.py`（20 字标题/正文/标签/3:4 分辨率与一致性/高危违禁与引流词/AI 味高频词）+ 逐页多模态看图三维度深检（视觉与信息流缩略图与 UI 安全区、文案点击欲与搜索 SEO、合规与事实口径）+ 闭环直接修文案并改代码重渲复检（2 轮熔断 + 好页防倒退锁 `Card Lock`）+ 项目级 `xhs-qa-rules.md` 错题本沉淀」架构。
- **Rationale**:
  - 开源方案要么耦合于重型工作台（如 `ZJU-REAL/Easel`），要么只审纯文本不审实际渲染图（如 `Harzva/xhs-skill-suite`、`coinluu/xhs-topic-strategist-skill`），无法覆盖代码批量出图项目最繁琐的「视觉排版 + 文案流量 + 合规口径」联合闭环纠错需求。
- **Explicitly Rejected Alternatives**:
  - 直接搬运重型社媒工作台或单点广告法违禁词 API：环境耦合重且无法逐页看图查错字/溢出/安全区或直接改代码重渲。
  - 将小红书运营体检规则全部塞进 `editorial-card-studio`：会膨胀 `/ed` 的上下文并混淆「视觉设计生产」与「平台流量/合规/发后复盘」职责。

## ADR-011: 将 `Fisher0012/ai-skills` 转为 MIT 开源仓库并完成脱敏与外部上手文档升级（2026-12-07）

- **Status**: Active
- **Decision**:
  1. 将 `Fisher0012/ai-skills` 可见性由 `private` 转为 `public`，新增根目录 `LICENSE`（MIT 协议，保留 `deep-research/` 与 `gemini-frontend-design/` 上游 Apache-2.0 声明）。
  2. 清理所有对外文档与 `SKILL.md` 中的硬编码本机路径（`/Users/donnie/Desktop/AI-Skills`），统一改为相对技能目录路径，确保外部用户克隆到任意环境开箱即用。
  3. 升级根目录 `README.md`，补充面向 Claude Code / Cursor / Codex / Gemini / Antigravity 的 2 分钟安装指南与 12 技能全览速查表。
- **Rationale**:
  - 配合小红书技能方法论笔记公开发布，让读者可直接克隆仓库并按需挑 1–2 个技能安装改造。
- **Explicitly Rejected Alternatives**:
  - 不做脱敏和路径相对化直接公开：会导致外部用户执行脚本路径报错并暴露本机用户名目录。
