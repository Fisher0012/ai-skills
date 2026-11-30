# Design System, CJK Typography & Anti-Slop Guardrails

This reference defines the non-negotiable visual floor for `editorial-card-studio`.

## 1. CJK (Chinese) Typography Rules

Chinese characters are full-width square glyphs with high visual density. Applying Western web typography defaults directly causes crowded, amateur output.

- **Font Families (max 2 per deck)**:
  - **Sans-serif stack**: `"PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Source Han Sans SC", "Microsoft YaHei", sans-serif`
  - **Editorial Serif stack**: `"Songti SC", "Noto Serif SC", "Source Han Serif SC", "LXGW WenKai", Georgia, serif`
  - **Numbers & Data**: Use `font-variant-numeric: tabular-nums` on the body font instead of introducing a 3rd monospace font (unless displaying literal code).
- **Line Height & Letter Spacing**:
  - **Display Cover Title**: `line-height: 1.18` to `1.28`, `letter-spacing: 0` to `0.02em`. NEVER use negative letter-spacing (`-0.02em` to `-0.05em`) or `0.9` line-height on Chinese headings.
  - **Card Heading (`h2`)**: `line-height: 1.32` to `1.42`, `letter-spacing: 0`.
  - **Body Copy & Lists**: `line-height: 1.70` to `1.82`, `letter-spacing: 0.01em`.
  - **Punctuation & Wrapping**: Apply `line-break: strict; word-break: normal; overflow-wrap: break-word;` and avoid orphan single-character lines at the end of headings.
- **No Fake Italics or Heavy Synthetic Stroke Inflation**: Never apply `font-style: italic` to Chinese text, and avoid synthetic outline thickening `> 0.5px` on dense Chinese glyphs (causes muddy, clogged strokes). Rely on native bold weights (`Hiragino Sans GB W6`, `PingFang SC Semibold`, `Noto Sans SC Bold`).
- **Strict CJK Punctuation & Mixed-Token Wrapping**: Never allow closing/pause punctuation (`，。！？；：、）》」』】`) to start a new line (避头标点), and keep ASCII/code tokens (such as `tokens.css` or `AGENTS.md`) unbroken across lines.
- **Dark-Mode Hairline Discipline**: On dark canvases (`#121417` / `#1B1F24`), use pre-blended muted slate hairlines (`#303640`) and low-saturation accent dividers rather than bright white outlines.
- **Readable Floor on 1080px-Wide Canvas (3:4 Mobile)**:
  - Body text must stay `>= 28px` (minimum hard floor `24px` for secondary captions/footers).
  - If content does not fit at `>= 28px`, cut words or split into 2 cards — never shrink text to cram it in.

## 2. Scale, Hierarchy & Whitespace Discipline

- **3-Size Body Limit**: Below the hero/cover headline, lock body typography to 3 consistent tokens (`--fs-h2`, `--fs-body`, `--fs-meta`). Differentiate sub-labels using font weight and color opacity rather than inventing intermediate sizes.
- **Negative Space Floor**: Keep 25% to 35% of every card as calm negative space (generous outer padding `--pad-x` / `--pad-y` and clear separation between title block and content block).
- **One Visual Focal Point Per Card**: Every card must have one unmistakable entry point (an oversized number, bold headline, crisp comparison table, or clean focal graphic).

## 3. Anti-Slop Blacklist (Strictly Prohibited)

- **No default AI palettes**: Do not default to dark-slate + neon-purple glow or generic warm-beige + terracotta unless explicitly requested by the brief or extracted from the user's reference image.
- **No decorative UI clutter**:
  - No `.eyebrow` / ALL-CAPS kicker labels perched above every heading.
  - No non-interactive rounded pill badges, category chips, or glowing tags sprinkled over cards.
  - No nested card-in-card boxes with heavy drop shadows (`box-shadow` blobs). Use whitespace, subtle 1px hairlines (`--border-subtle`), or gentle surface tint (`--bg-surface`) to group elements.
  - No fake telemetry (`LIVE` dots, `01 / 04` decorative counters when not a real sequence, fake progress bars).
- **No Chinese AI-Slop Copy Clichés**: Avoid hollow filler words in generated headlines and summaries such as 「赋能」「重塑」「一站式」「全景洞察」「颠覆性」「维度拉满」「闭环落地」(unless the user's source text explicitly uses them). Lead with concrete facts, numbers, or sharp takeaways.

## 4. Contrast & Accessibility Floor

- Primary text (`--ink-primary`) against canvas (`--bg-canvas`) and surface (`--bg-surface`) must meet **WCAG AA >= 4.5:1** (aim for >= 7:1 on mobile cards).
- Muted metadata (`--ink-muted`) must meet **>= 4.5:1** for body size or **>= 3.0:1** for large bold elements.
- Never place low-contrast text directly over busy photos without a clean solid backing surface or subtle gradient scrim.
