---
name: save
description: Seal the current project session and persist all progress, decisions, lessons learned, and deliverables to GitHub via LocalGitHubQueue. Trigger ALWAYS and IMMEDIATELY whenever the user types "/save", "封箱", or asks to seal/save the current session to Git before closing a window.
allowed-tools: client
---
# save

Seal the current project window using high-fidelity Compaction, mini-ADR and Reflexion distillation, deterministic Poka-Yoke validation, and a verified checkpoint push via the local GitHub queue.

## When to Use

- The user sends `/save` (standalone or with a repo or project name).
- The user asks to seal, checkpoint, or wrap up a window before switching to a new conversation or another AI tool (such as Antigravity).

## Steps

1. Identify the target GitHub repository (`Fisher0012/<repo>`).
   - Check the current conversation context or connected local folder first.
   - If multiple candidate repos plausibly match, list them and ask the user to pick one before writing.

2. Sync the target repository first via the local GitHub queue (`git_sync` with fast-forward pull) so remote changes from Antigravity or another window are not overwritten.
   - If the repository does not yet have `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), and `context/`, initialize them cleanly.

3. Run high-fidelity Compaction into the repository's `context/` memory files (keep decisions, rejected alternatives, Reflexion scars, blockers, and next P0; discard noisy trial-and-error logs):
   - `context/CURRENT_STATE.md` (hard cap 120 lines, overwrite in place): current stage gate, active milestone, tool division (`[Gemini]` vs `[Antigravity]`), blockers, and next P0 step.
   - `context/TASKS.json`: update task statuses (`todo`, `in_progress`, `done`, `blocked`), `verified_at`, and `commit_sha`. Never mark `done` without objective verification and a `verified_at` timestamp.
   - `context/DECISIONS_AND_LESSONS.md` (append-only): record locked decisions in mini-ADR format (Date, Decision, Rationale, Explicitly Rejected Alternatives, Status) and mistakes in Reflexion format (Root Cause, Trigger, New Rule). Mark superseded entries `[DEPRECATED]` instead of deleting.
   - `context/SESSION_LOG.md` (reverse-chronological, hard cap 200 lines or top 15 entries): prepend a timestamped `[Gemini]` entry summarizing completed work, changed files, and handoff notes. Archive older entries to `context/archive/SESSION_LOG_YYYY-MM.md` when exceeding limits.

4. Check Rule Pruning hygiene:
   - If `AGENTS.md` exceeds 130 lines, prune obsolete rules and keep only high-signal commands, permissions boundaries, and active redlines (hard cap 150 lines).

5. Run the deterministic Poka-Yoke guardrail before pushing:
   - Execute `python3 /tmp/context_guard.py <repo_dir>` (or the repo's `.githooks/pre-commit`) to verify line budgets, `TASKS.json` schema, and zero secrets, cookies, or files larger than 10MB. Fix any reported failure before committing.

6. Submit a `git_commit_push` job to the local GitHub queue using a conventional commit message (for example `chore(context): save session state and handoff`).
   - Never use `git push --force`. If remote diverged or conflicted, push to a dated branch `ai/save-YYYYMMDD-HHMM` and notify the user to merge.

7. Verify the queue response has `"ok": true` and `"pushed": true`, then reply concisely with:
   - The pushed `commit SHA` and clickable GitHub repository URL.
   - A 3-line maximum handoff summary confirming it is safe to close the window.
