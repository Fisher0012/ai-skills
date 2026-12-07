---
name: editorial-card-studio
description: Trigger ALWAYS and IMMEDIATELY whenever the user types "/ed" (or asks to use editorial-card-studio). Design and render publication-grade editorial graphic cards, multi-slide social decks, and high-impact magazine/poster covers (3:4, 16:9, 1:1) using a Design-System-Driven HTML/CSS + Playwright pipeline and a two-stage art-directed visual centerpiece workflow. Supports Reference-to-Tokens style extraction (DESIGN.md + tokens.css), 5 curated themes, 5 modular Grid/Auto-Layout master templates, strict CJK typography and anti-slop guardrails, and deterministic DOM + visual screenshot self-critique. Use when creating or redesigning social media graphic cards (Xiaohongshu, WeChat, X), knowledge carousels, covers, or exhibition-grade posters.
---
# editorial-card-studio

Produce crisp, magazine-grade graphic cards, multi-page editorial decks, and scroll-stopping covers by separating **visual tokens** (`DESIGN.md` + `tokens.css`), **modular master layouts** (`deck-shell.html`), and **content data** (`deck.json`), verified by deterministic DOM checks and mandatory visual screenshot self-critique.

Resolve all `scripts/`, `references/`, and `assets/` paths relative to this skill directory (repo: `Fisher0012/ai-skills`).

## When to Use

- The user types `/ed` (for example `/ed 帮我做4张小红书图文` or `/ed 照这张参考图做个封面`).
- Creating multi-slide Chinese or bilingual social graphic cards (3:4 Xiaohongshu carousels, 16:9 covers/decks, 1:1 square quote cards).
- Translating a rough content idea or 1 to 2 visual reference images into a reusable, editable style token set before rendering.
- Designing high-impact editorial covers or posters (Swiss Brutalist, Risograph, Klein-Blue collage, 3D architectural/optical covers) using a two-stage visual centerpiece workflow.

## Two Production Tracks

- **Track A — Programmatic Multi-Card Deck (HTML/CSS + Playwright / Pillow)**: Best for dense Chinese copy, carousels, comparison tables, checklists, and repeatable series where single-word edits and instant theme swaps matter.
- **Track B — Two-Stage High-Impact Cover / Poster**: Best for scroll-stopping single covers requiring bespoke 3D/collage/editorial photography. Stage 1 generates a strictly zero-text visual centerpiece aligned to the target palette; Stage 2 composites the centerpiece with bold art-directed typography and performs character-by-character Chinese typo inspection.

## Workflow

1. **Lock Visual Direction (Reference-to-Tokens or Starter Theme)**:
   - With 1 to 2 reference images: follow `references/reference-to-tokens.md`, run `python3 scripts/extract_palette.py <image_path> --json` to sample real hex colors and WCAG AA contrast pairs, inspect layout rhythm visually, and output `DESIGN.md` + `tokens.css`.
   - Without reference images: choose from the 5 starter themes in `assets/themes/` (`editorial-paper.css`, `swiss-ink.css`, `midnight-slate.css`, `gallery-minimal.css`, `warm-editorial-tri.css`) and tweak only CSS custom properties.
   - Keep subsequent style refinements token-only without rewriting master HTML templates.

2. **Plan Editorial Pacing and Content (`deck.json`)**:
   - Break multi-card content into 1 cover + 3 to 6 focused cards (one clear thesis per card).
   - Map cards to the 5 modular layouts in `assets/templates/deck-shell.html`: `cover`, `insight`, `checklist`, `comparison`, or `split-visual`.
   - Set `ratio` to `3:4` (1080x1440), `16:9` (1920x1080), or `1:1` (1080x1080).

3. **Enforce Anti-Slop and CJK Typography Guardrails (`references/design-system-and-cjk.md`)**:
   - At most 2 font families and 3 body font-size steps; body text on 1080px canvas stays >= 28px (hard floor 24px).
   - CJK rules: body `line-height` 1.68 to 1.82, heading `letter-spacing` >= 0 (never negative tracking), no fake CSS italics, strict line-start punctuation avoidance (避头标点), word-aware English/token wrapping, and `tabular-nums`.
   - Avoid heavy synthetic stroke inflation (`> 0.5px`) on dense Chinese headings; rely on native bold weights (`Hiragino Sans GB W6` / `PingFang SC`).
   - In dark themes (`midnight-slate`), use pre-blended muted slate hairlines (`#303640`) rather than harsh bright-white borders.
   - Zero AI slop unless explicitly matched to user references: no hollow buzzwords, no nested card-in-card clutter, keep 25% to 35% breathing room.

4. **Render and Pass the DOM QA Gate**:
   - For Track A: run `node scripts/render_cards.mjs --deck deck.json --theme tokens.css --out out/` (or 2x-supersampled Pillow fallback with macOS `Hiragino Sans GB` when headless Chromium is unavailable) and fix any overflow, clipping, or font-floor failures.
   - For Track B: generate the zero-text centerpiece first, then composite the final cover/poster at the target aspect ratio.

5. **Visual Screenshot Self-Critique (Mandatory)**:
   - Open and visually inspect every rendered PNG before delivering: verify zero Chinese typos, zero leading punctuation on new lines, zero mid-word English splits, clean dark/light border contrast, and balanced margins. Fix defects in one focused pass.

## Gotchas

- Never use a text-to-image model to render dense multi-paragraph Chinese body copy; use Track A (HTML/CSS) for carousels and reserve Track B for high-impact covers or `visual` slots.
- Never copy Western frontend negative letter-spacing or tight `0.95` line-height onto Chinese titles.
