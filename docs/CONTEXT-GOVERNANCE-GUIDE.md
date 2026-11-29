# 全局上下文管理机制（v3.0）安装与使用规则手册

**全局上下文管理机制（v3.0）** 是一套轻量、不依赖外部数据库的跨 AI（Gemini + Antigravity）Git 记忆与防漂移系统。核心思想是：**把 GitHub 仓库作为唯一事实来源（Single Source of Truth）**，通过固定结构、行预算限制与确定性脚本门禁，杜绝长对话失忆、跨窗口漂移和脏数据入库。

它由 **3 个技能 + 1 个防呆脚本** 组成：
1. [`git-project-governance`](../git-project-governance/SKILL.md)：定义仓库记忆结构、盘中反漂移纪律与定期裁剪规则。
2. [`resume`](../resume/SKILL.md)：新窗口或切换工具时一键拉取最新进度并完成对齐。
3. [`save`](../save/SKILL.md)：关窗口前高保真压缩状态、过检并推送检查点。
4. [`context_guard.py`](../git-project-governance/scripts/context_guard.py)：确定性防呆脚本（Poka-Yoke），提交前自动拦截超行、假完成、密钥泄露、大文件与漏更新记忆。

---

## 1. 怎么安装

### 第一步：导入 3 个技能到 Gemini
1. 通过 **Skills Manager** 分别导入以下 3 个目录（注意 `git-project-governance/` 包含 `scripts/context_guard.py`，需整目录导入）：
   - `git-project-governance/`
   - `resume/`
   - `save/`
2. 确认 3 个技能均已启用。

### 第二步：部署全局防呆脚本（本机执行一次）
将校验脚本复制到 `/tmp/context_guard.py`（或直接从本仓库路径调用），便于 Gemini 队列和本地 Git 钩子统一执行：

```bash
cp /Users/donnie/Desktop/AI-Skills/git-project-governance/scripts/context_guard.py /tmp/context_guard.py
chmod +x /tmp/context_guard.py
```

### 第三步：接入任意项目仓库（新旧仓库通用）
在目标仓库中准备以下 6 个核心文件（可直接让 AI 按 `git-project-governance` 自动初始化）：
- `AGENTS.md`（根目录，**≤ 150 行**）：项目概述、校验命令、权限边界（Freely Do / Ask First / Never Do）、高频红线。
- `CLAUDE.md`（根目录，**仅 1 行**）：内容固定为 `@AGENTS.md`，避免多处维护导致规则分叉。
- `context/CURRENT_STATE.md`（**≤ 120 行**，原地覆写）：当前阶段门禁、里程碑、工具分工、阻塞项、下一步 P0。
- `context/TASKS.json`：结构化任务数组，每项含 `id`、`title`、`priority`、`status`（`todo|in_progress|done|blocked`）、`acceptance_criteria`、`verified_at`、`commit_sha`。
- `context/DECISIONS_AND_LESSONS.md`（仅追加）：mini-ADR（含明确否决的备选方案）与 Reflexion（踩坑复盘），废弃条款标 `[DEPRECATED]` 不删除。
- `context/SESSION_LOG.md`（倒序，**≤ 200 行 / 最近 15 条**）：标注 `[Gemini]` 或 `[Antigravity]` 的交接日志，超限归档到 `context/archive/SESSION_LOG_YYYY-MM.md`。

可选（推荐在本地开发仓库开启 pre-commit 钩子，供 Antigravity / 终端提交时自动触发）：

```bash
git config core.hooksPath .githooks
chmod +x .githooks/pre-commit
```

---

## 2. 日常使用规则（标准生命周期）

### 阶段一：开新窗口 / 切换工具 → `/resume`
- **输入**：`/resume <仓库名或项目名>`（如果当前对话已连接本地仓库，直接发 `/resume` 即可）。
- **AI 会做什么**：
  1. 拉取远端最新代码（若本地有未提交改动，会先提醒，绝不覆盖）。
  2. 按渐进式披露只读 Tier 1 文件（`AGENTS.md`、`CURRENT_STATE.md`、`TASKS.json`、有效 ADR、最近 3–5 条 `SESSION_LOG.md`），不读冻结的旧 `handoff/` 或 `archive/`。
  3. 输出 **≤ 5 行对齐简报**（仓库链接、最新 Commit 与来源工具、当前阶段、核心红线、下一步 P0），确认一致后再开工。

### 阶段二：工作进行中 → 盘中反漂移纪律
- **实时记录 ADR**：只要拍板了新方向或否决了某个方案，**当轮立刻**追加到 `DECISIONS_AND_LESSONS.md` 并提交，不等到 `/save`。
- **实时记录 Reflexion**：一旦你指出 AI 犯错或跑偏，**当轮立刻**记录「症状 → 根因 → 触发点 → 新规则」，高频踩坑直接晋升进 `AGENTS.md` 红线。
- **阶段门禁自检**：重大动作前用 1–2 行声明当前阶段、遵守的红线与目标 P0；同一路径连续失败 2 次必须停手、复盘根因并切换策略或升级给你拍板。

### 阶段三：结束窗口 / 准备切换工具 → `/save`
- **输入**：`/save`、`封箱` 或 `结束窗口`。
- **AI 会做什么**：
  1. 先同步远端防止覆盖另一工具的提交。
  2. 高保真压缩本轮进展到 `context/*`（保留决策、否决方案、教训、阻塞与下一步 P0，丢弃试错噪音）。
  3. 检查 `AGENTS.md` 是否超过 130 行（超过则触发精简）。
  4. **强制跑 `context_guard.py` 校验**，不通过就先修再提。
  5. 通过 `LocalGitHubQueue` 提交并推送（严禁 `--force`；遇冲突推至 `ai/save-YYYYMMDD-HHMM` 分支并提醒你合并）。
  6. 返回已推送的 **Commit SHA + 仓库链接 + ≤ 3 行交接摘要**，确认可安全关窗。

---

## 3. 防呆脚本 `context_guard.py` 拦截规则

每次提交前运行 `python3 /tmp/context_guard.py <repo_dir>`，会自动检查 4 道红线：
1. **防上下文腐烂（Context Rot）**：`AGENTS.md` ≤ 150 行、`CURRENT_STATE.md` ≤ 120 行、`SESSION_LOG.md` ≤ 200 行。
2. **防虚假完成（Verification Gate）**：`TASKS.json` 中任何标为 `done` 的任务必须填写 `verified_at` 时间戳，且 `status` 必须合法。
3. **防安全与体积事故**：拦截 `.env`、`cookies*.txt`、`credentials.json`、常见密钥/私钥模式（`ghp_`、`github_pat_`、`sk-`、`BEGIN PRIVATE KEY`）以及超过 10MB 的二进制文件。
4. **防记忆脱节（Memory Sync Gate）**：只要本次提交改了业务文件，就必须同时更新至少一个 `context/` 记忆文件（仅修极小拼写错误时可用 `SKIP_CONTEXT_CHECK=1` 显式放行）。

---

## 4. 定期维护与避坑

- **每 10 个会话或 `AGENTS.md` 超过 130 行时做一次规则瘦身**：删掉已过时的临时补丁规则，把旧日志归档到 `context/archive/`。
- **绝不双写规则**：`CLAUDE.md` 永远只保留 `@AGENTS.md` 一行。
- **历史归档严格隔离**：一旦仓库启用了 `context/`，旧的 `handoff/`、`archive/` 只作历史存档，不再当活跃规则读取。
- **macOS 桌面权限注意**：`LocalGitHubQueue` 后台进程受 macOS TCC 限制无法直接操作 `/Users/donnie/Desktop` 下的仓库，通过 `/tmp/gemini_gh_queue/repos/Fisher0012__<repo>` 镜像同步推送后再与桌面目录保持一致即可。
