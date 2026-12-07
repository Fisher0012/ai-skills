---
name: xhs-note-qa
description: Trigger ALWAYS and IMMEDIATELY whenever the user types "/xhs", "/xhs report", or "/xhs review", or asks to audit, critique, debug, polish, compliance-check, or post-publish analyze Xiaohongshu (小红书 / RedNote) graphic notes (图文笔记), carousels, covers, titles, body copy, or tags. Defaults to Closed-Loop Mode ("/xhs"): runs a deterministic pre-scan script plus multimodal 3-pillar audit (visual/layout + copy/CTR/SEO + compliance/fact accuracy), directly fixes copy and code/HTML/script renders with Card Lock anti-regression protection, re-verifies up to 2 loops, and logs recurring rules into project-level xhs-qa-rules.md. Use "/xhs report" for read-only diagnostics and "/xhs review" for post-publish performance retros.
allowed-tools: client
---
# xhs-note-qa

Automate the tedious detail-checking of Xiaohongshu graphic notes by combining a deterministic Python pre-scanner, full-slide multimodal visual inspection, copy/compliance optimization, and closed-loop code re-rendering with anti-regression protection.

Script and reference root: `/Users/donnie/Desktop/AI-Skills/xhs-note-qa` (repo: `Fisher0012/ai-skills`).

## When to Use

- `/xhs` (Default Closed-Loop Audit & Fix): Inspect rendered images + copy + render code, fix P0/P1 issues directly (copy edits + HTML/CSS/JSON/script re-render), re-verify, and update `xhs-qa-rules.md`.
- `/xhs report` (Read-Only Diagnostic): Output a prioritized P0/P1/P2 audit report with exact rewrite suggestions and visual fix instructions without modifying any files.
- `/xhs review` (Post-Publish Performance Retro): Diagnose published note metrics (impressions, CTR, saves, comments, follows) to isolate funnel leaks and update `xhs-qa-rules.md`.
- Any user request to check Xiaohongshu note quality, catch visual/layout bugs, remove AI-slop tone, screen banned/shadowban words, or tighten title/cover CTR before posting.

## Step 0: Locate Note Bundle & Project Rules

1. Identify all available inputs in the current workspace or user message:
   - Rendered slide images (`*.png`, `*.jpg`, `*.webp`), ordered from cover (`01`) to ending card.
   - Note copy: title, body text, and hashtags (`*.md`, `*.txt`, `*.json`, or inline chat text).
   - Source generator (if present): `deck.json`, HTML/CSS template, `/ed` assets, or local Python/Node render script.
2. Check for a project-level `xhs-qa-rules.md` in the workspace root or `context/`. If present, load it first so account persona, past mistakes, and custom banned phrases are enforced automatically.
3. If the user provided only copy (no images) or only images (no copy), audit the available pillars cleanly and note what was skipped instead of guessing missing assets.

## Step 1: Deterministic Pre-Scan (Run Before Multimodal Review)

Run the zero-dependency scanner on the note's copy file and image directory:

```bash
python3 /Users/donnie/Desktop/AI-Skills/xhs-note-qa/scripts/audit_xhs_note.py --copy <copy_file> --images <images_dir>
```

The script verifies objective hard constraints:

- Title character count (Xiaohongshu hard limit `<= 20` CJK chars) and body length (`<= 1000` chars).
- Hashtag count (target `3-8` relevant tags; flags `0` or `> 10` spam tags).
- Image resolution (`>= 720px` width), consistent `3:4` aspect ratio (`0.75 +/- 0.03`), and file size (`<= 10 MB`).
- High-risk advertising absolutes, off-platform diversion triggers, unverified guarantee phrasing, and common AI-slop filler expressions.

## Step 2: Multimodal 3-Pillar Audit

Read `/Users/donnie/Desktop/AI-Skills/xhs-note-qa/references/xhs-qa-rubric.md` for detailed thresholds and safe rewrites. Inspect every rendered image directly via `client:view_file` (never judge visual layout solely from HTML or Python code).

### Pillar A: Visual & Layout QA (Every Slide)

1. **Feed Thumbnail Test (Cover Only)**: Judge the cover as if shrunk to mobile 2-column feed width (~180px). Verify a 1.5-second focal hook, high contrast, zero wall-of-text clutter, and clean breathing room.
2. **Typography & CJK Precision**: Catch typos, clipped or overflowing text, line-start punctuation (避头标点), mid-word English splits, crowded margins, and inconsistent header/footer/badge alignment across slides.
3. **Xiaohongshu UI Safe Zones**: Ensure key text and focal graphics stay clear of the top-right slide counter (`1/N`), bottom-left caption overlay, and bottom edge pagination dots.
4. **Image-Copy Alignment**: Verify that the cover promise, slide sequence, and body copy share identical numbers, dates, terminology, and logical flow.

### Pillar B: Copy, CTR & Search SEO

1. **Title & Opening Hook**: Keep title within 20 characters with concrete value, curiosity, or pain-point framing (no clickbait mismatch). Make the first 2 lines of the body earn the "expand" tap immediately.
2. **Human Voice & Anti-AI-Slop**: Remove textbook transitions, hollow buzzwords, and stiff summary blocks. Keep mobile-scannable short paragraphs and a natural CTA that triggers saves or comments without begging.
3. **Search SEO & Hashtags**: Front-load real user search terms in the title and opening lines, paired with 4-7 layered hashtags (broad niche + specific pain point + long-tail query).

### Pillar C: Compliance, Persona & Fact Accuracy

1. **Platform Compliance & Shadowban Defense**: Replace absolute claims, off-platform contact triggers, and risky financial/medical promises with safe, natural equivalents that keep persuasive punch.
2. **Persona & Fact Integrity**: Check tone consistency against `xhs-qa-rules.md` (if present). Flag unverified statistics, stale dates, or contradictions between slides and caption.

## Step 3: Execute by Mode

Classify every finding as:

- **P0 (Blocker)**: Typos, clipped/broken layout, high-risk banned/diversion words, factual/data contradictions, unreadable cover, or wrong aspect ratio.
- **P1 (High Impact)**: Weak cover hierarchy or title CTR, heavy AI-slop tone, missing search keywords, safe-zone crowding, or weak image-copy pacing.
- **P2 (Optional Polish)**: Minor spacing, micro-copy rhythm, or aesthetic refinements.

### Mode 1: Default Closed-Loop (`/xhs`)

1. Present a concise P0/P1 summary table (what failed and where).
2. Fix all P0 and P1 issues directly:
   - Rewrite copy (title, body, tags) in place or output clean ready-to-paste replacement if copy came from chat.
   - Patch the underlying HTML/CSS/`deck.json`/render script (respecting `/ed` token boundaries when present) and re-render affected slides.
3. **Card Lock (Anti-Regression Rule)**: On round 2+, lock slides and copy sections that already passed. Modify and re-render ONLY flagged slides or sections.
4. **Mandatory Re-Verify**: Re-run `audit_xhs_note.py` AND visually inspect every re-rendered image with `client:view_file` to confirm zero new regressions.
5. **2-Loop Circuit Breaker**: Stop after at most 2 fix-and-verify loops. If an issue remains (such as missing primary facts or a subjective creative call), halt cleanly and ask the user for a decision.
6. **Persist Lessons**: If a new recurring account rule or pitfall emerged, append a short bullet to the project's `xhs-qa-rules.md`.

### Mode 2: Read-Only Report (`/xhs report`)

- Do not edit any files or run render scripts.
- Deliver a concise report grouped by P0 / P1 / P2 with exact replacement text (2-3 title options + polished body/tags) and slide-by-slide visual fix instructions.

### Mode 3: Post-Publish Performance Retro (`/xhs review`)

1. Collect the published note (images + copy) and metrics provided by the user (impressions, CTR, likes, saves, comments, shares, follows).
2. Diagnose the primary funnel bottleneck using `references/xhs-qa-rubric.md`:
   - Low CTR (`< 5%` on cold feed): Cover/title/search-intent mismatch.
   - Healthy CTR but low save/comment ratio: Inner-slide payoff, density, or CTA weakness.
   - Sudden impression stall (`< 200` views): Compliance, originality/duplication, or account-weight flag.
3. Output 3 concrete, testable adjustments for the next note and append verified winning or losing patterns to `xhs-qa-rules.md`.

## Gotchas

- Never claim visual layout passed without opening the actual rendered PNG/JPG files via `client:view_file`.
- Never over-sanitize copy into bland corporate prose when fixing banned words; swap risky phrasing for vivid, concrete, compliant expressions.
- Never silently invent missing source statistics or dates during fact cleanup; flag the gap for the user instead.
- Never overwrite slides that already passed QA when iterating on a single broken card.
