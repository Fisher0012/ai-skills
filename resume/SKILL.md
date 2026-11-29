---
name: resume
description: Resume a GitHub project in a new or existing window by syncing the latest repository state, reading AGENTS.md and context memory files, and returning a concise alignment brief before starting work. Trigger whenever the user types "/resume", "新窗口接力", or asks to resume or continue a project.
allowed-tools: client
---
# resume

Resume a project in any new or existing conversation window using Progressive Disclosure and Read-back alignment, pulling the latest GitHub repository state before starting new work.

## When to Use

- The user types `/resume` (alone or followed by a project or repository name).
- The user opens a new window to continue an ongoing project previously worked on in Gemini or Antigravity.

## Steps

1. Identify the target GitHub repository for the project.
   - If the user included a project or repository name, match it against known project repositories or list recent repositories via the local GitHub queue.
   - If the user typed bare `/resume` without a repository name, inspect the connected local folder for a Git repository first; if none is connected, list the 8 most recently updated repositories and ask which one to resume.

2. Sync the latest repository state using the local GitHub queue (`git_sync` with fast-forward pull).
   - If uncommitted local changes are detected, report them clearly before proceeding and do not discard or overwrite them.

3. Load context using Progressive Disclosure (Tier 1 first to protect the attention budget):
   - Read `AGENTS.md` (and `CLAUDE.md` if separate).
   - Read `context/CURRENT_STATE.md` and `context/TASKS.json`.
   - Read active entries in `context/DECISIONS_AND_LESSONS.md` (skip `[DEPRECATED]` details unless directly asked).
   - Read only the top 3 to 5 entries of `context/SESSION_LOG.md`.
   - Load `context/PROCESS.md` or open GitHub Issues on demand when relevant to the current stage.
   - Ignore legacy `handoff/` and `archive/` folders as active rules once `context/` exists (prevents stale context poisoning).

4. Reply with a concise Read-back alignment brief (5 lines maximum) before executing new work, unless the user also gave an immediate task alongside `/resume`:
   - Repository link, branch, and latest commit SHA (noting whether the latest log entry came from `[Gemini]` or `[Antigravity]`).
   - Current stage gate and verified milestone status.
   - Top active redlines or explicitly rejected alternatives from `DECISIONS_AND_LESSONS.md`.
   - Next highest-priority (P0) task ready to execute.
