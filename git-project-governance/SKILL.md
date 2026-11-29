---
name: git-project-governance
description: Apply the v3.0 cross-AI GitHub project governance and anti-drift context engineering system across Gemini and Antigravity. Use when initializing a repository's AGENTS.md and context memory structure, enforcing real-time ADR and Reflexion updates, running stage-gate checks, pruning bloated rules, or auditing repository compliance.
allowed-tools: client
---
# git-project-governance

Maintain a lightweight, AI-agnostic GitHub project memory and anti-drift governance system shared across Gemini and Antigravity without external databases or heavy infrastructure.

## When to Use

- Initializing or upgrading a repository to the v3.0 `AGENTS.md` and `context/` memory structure.
- Recording a major direction change, rejected alternative, or mistake postmortem in real time during a project conversation.
- Running periodic rule pruning or auditing repositories for context rot and memory compliance.

## Steps

1. Organize repository memory into four non-overlapping files using Progressive Disclosure:
   - `AGENTS.md` (repo root, hard cap 150 lines): project overview, exact verification commands, permissions boundary (Freely Do, Escalate Only, Never Do), and stage-gate iron rules.
   - `CLAUDE.md` (repo root, 1 line): `@AGENTS.md` so all tools share one source of truth.
   - `context/CURRENT_STATE.md` (hard cap 120 lines, overwrite in place): active stage gate, milestone, tool division (`[Gemini]` vs `[Antigravity]`), blockers, and next P0 step.
   - `context/TASKS.json`: structured task array with `id`, `title`, `priority`, `status` (`todo`, `in_progress`, `done`, `blocked`), `acceptance_criteria`, `verified_at`, and `commit_sha`. Never mark `done` without verification and `verified_at`.
   - `context/DECISIONS_AND_LESSONS.md` (append-only): mini-ADR entries (Date, Decision, Rationale, Explicitly Rejected Alternatives, Status) and Reflexion entries (Symptom, Root Cause, Trigger, New Rule). Mark superseded items `[DEPRECATED]` instead of deleting.
   - `context/SESSION_LOG.md` (reverse-chronological, hard cap 200 lines or top 15 entries): timestamped handoffs tagged `[Gemini]` or `[Antigravity]`. Archive older entries to `context/archive/SESSION_LOG_YYYY-MM.md`.
   - `context/PROCESS.md` (for multi-stage projects): fixed stage order, entry and exit gates, and stop-the-line rules.

2. Isolate stale archives:
   - Treat legacy `handoff/` and `archive/` folders as frozen historical records once `context/` exists. Never load them as active rules.

3. Enforce in-session anti-drift discipline:
   - Capture decisions and corrections immediately in the same turn (do not wait for `/save`) and push a checkpoint commit.
   - Before major proposals or stage transitions in long conversations, state in 1 to 2 lines the active stage gate, respected redline, and target P0 task.
   - Stop after 2 consecutive failures on the same path, record the root cause, and switch strategy or escalate.

4. Enforce deterministic guardrails before pushing:
   - Run `scripts/context_guard.py` (or `.githooks/pre-commit`) to validate line limits, `TASKS.json` schema, and zero secrets, cookies, or files larger than 10MB before committing.
   - Never use `git push --force` or destructive repository actions; on remote conflict or risky refactor, push to a dated branch `ai/<topic>-YYYYMMDD-HHMM` and notify the user.

5. Prune rules periodically:
   - Every 10 sessions or when `AGENTS.md` exceeds 130 lines, remove obsolete workaround rules and archive older session logs so startup context stays sharp.
