#!/usr/bin/env python3
"""
Poka-Yoke Deterministic Guardrail (v3.0)
Shared by Gemini (LocalGitHubQueue) and Antigravity (.githooks/pre-commit).
Checks:
1. Context Rot line budgets (AGENTS.md <= 150, CURRENT_STATE.md <= 120, SESSION_LOG.md <= 200)
2. TASKS.json schema & verified_at enforcement for 'done' items
3. Secret / credential / cookie / >10MB binary blocking on staged files
4. Activity-to-Memory sync gate: if context/ exists and non-context files are staged,
   require at least one context/ file to be updated (override with SKIP_CONTEXT_CHECK=1)
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

LINE_LIMITS = {
    "AGENTS.md": 150,
    "context/CURRENT_STATE.md": 120,
    "context/SESSION_LOG.md": 200,
}

SECRET_PATTERNS = [
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub classic token (ghp_)"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "GitHub fine-grained PAT"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "Private key block"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API secret key (sk-)"),
]

BLOCKED_FILENAMES = re.compile(r"(^|/)\.env(\.|$)|cookies.*\.txt$|credentials\.json$", re.IGNORECASE)
MAX_FILE_BYTES = 10 * 1024 * 1024  # 10 MB


def run_git(args, cwd):
    proc = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return proc.returncode, proc.stdout, proc.stderr


def check_repo(repo_dir: Path) -> list[str]:
    errors = []

    # 1. Line budgets (Context Rot prevention)
    for rel, limit in LINE_LIMITS.items():
        p = repo_dir / rel
        if p.exists():
            count = len(p.read_text(encoding="utf-8", errors="ignore").splitlines())
            if count > limit:
                errors.append(
                    f"[Context Rot] {rel} has {count} lines (limit <= {limit}). "
                    f"Compact or archive older entries before committing."
                )

    # 2. TASKS.json schema validation
    tasks_path = repo_dir / "context/TASKS.json"
    if tasks_path.exists():
        try:
            data = json.loads(tasks_path.read_text(encoding="utf-8"))
            items = data if isinstance(data, list) else data.get("tasks", [])
            if not isinstance(items, list):
                errors.append("[Schema] context/TASKS.json must be a JSON array or contain a 'tasks' array.")
            else:
                valid_status = {"todo", "in_progress", "done", "blocked"}
                for idx, item in enumerate(items):
                    if not isinstance(item, dict):
                        continue
                    st = item.get("status")
                    if st and st not in valid_status:
                        errors.append(f"[Schema] TASKS.json item #{idx} has invalid status '{st}'.")
                    if st == "done" and not item.get("verified_at"):
                        tid = item.get("id", f"#{idx}")
                        errors.append(
                            f"[Verification Gate] TASKS.json item '{tid}' is marked 'done' without 'verified_at'."
                        )
        except json.JSONDecodeError as e:
            errors.append(f"[Schema] context/TASKS.json is invalid JSON: {e}")

    # 3. Staged files: secrets, blocked files, >10MB binaries & memory sync gate
    rc, out, _ = run_git(["diff", "--cached", "--name-only", "--diff-filter=ACM"], repo_dir)
    staged_files = [f for f in out.strip().splitlines() if f] if rc == 0 and out.strip() else []

    if staged_files:
        for rel in staged_files:
            if BLOCKED_FILENAMES.search(rel):
                errors.append(f"[Security] Blocked sensitive filename staged: {rel}")
                continue
            p = repo_dir / rel
            if not p.exists() or not p.is_file():
                continue
            size = p.stat().st_size
            if size > MAX_FILE_BYTES:
                errors.append(f"[Size Gate] Staged file exceeds 10MB ({size // (1024*1024)}MB): {rel}")
                continue
            if size <= 1024 * 1024:
                content = p.read_text(encoding="utf-8", errors="ignore")
                for pattern, label in SECRET_PATTERNS:
                    if pattern.search(content):
                        errors.append(f"[Security] Potential {label} detected in staged file: {rel}")

        # 4. Activity-to-Memory sync gate (only on repos initialized with context/)
        if (repo_dir / "context").is_dir() and os.environ.get("SKIP_CONTEXT_CHECK") != "1":
            has_non_context = any(
                not (f.startswith("context/") or f in {"AGENTS.md", "CLAUDE.md"})
                for f in staged_files
            )
            has_context_update = any(
                f in {"context/CURRENT_STATE.md", "context/SESSION_LOG.md", "context/DECISIONS_AND_LESSONS.md", "context/TASKS.json"}
                for f in staged_files
            )
            if has_non_context and not has_context_update:
                errors.append(
                    "[Memory Sync Gate] Staged project changes without updating any context/ memory file "
                    "(CURRENT_STATE.md / SESSION_LOG.md / DECISIONS_AND_LESSONS.md / TASKS.json). "
                    "Update memory first, or set SKIP_CONTEXT_CHECK=1 for trivial typo fixes."
                )

    return errors


def main():
    repo_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    errors = check_repo(repo_dir)
    if errors:
        print("❌ Context Guard (Poka-Yoke v3.0) blocked this commit:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ Context Guard (Poka-Yoke v3.0) passed.")
    sys.exit(0)


if __name__ == "__main__":
    main()
