---
name: editorial-card-studio
description: Design and render publication-grade editorial graphic cards and multi-slide social decks (3:4, 16:9, 1:1) using a Design-System-Driven HTML/CSS + Playwright pipeline. Supports Reference-to-Tokens style extraction (DESIGN.md + tokens.css), 5 modular Grid/Auto-Layout master templates, strict CJK typography and anti-slop guardrails, and deterministic DOM + visual screenshot self-critique. Use when creating or redesigning social media graphic cards (Xiaohongshu, WeChat, X), knowledge carousels, covers, or visual summaries.
---
# editorial-card-studio

Produce crisp, magazine-grade graphic cards and multi-page editorial decks by separating **visual tokens** (`DESIGN.md` + `tokens.css`), **modular master layouts** (`assets/templates/deck-shell.html`), and **content data** (`deck.json`), verified by deterministic DOM checks and visual screenshot critique.

## When to Use

- Creating multi-slide Chinese or bilingual social graphic cards (3:4 Xiaohongshu carousels, 16:9 covers/decks, 1:1 square cards).
- Translating a rough content idea or 1 to 2 visual reference images into a reusable, editable style token set before rendering.
- Upgrading rough AI-generated graphics into consistent, publication-grade editorial layouts without text corruption or layout overflow.

## Workflow

### Step 1: Lock Visual Direction (Reference-to-Tokens or Starter Theme)

- **If the user supplies 1 to 2 reference images**: Follow `references/reference-to-tokens.md`. Run `python3 scripts/extract_palette.py <image_path>` to sample real hex colors and WCAG AA contrast pairs, inspect layout rhythm and typography mood visually, and output a project `DESIGN.md` plus a custom `tokens.css`. Never guess hex codes by eye or copy copyrighted illustrations pixel-for-pixel.
- **If the user has a rough idea with no reference image**: Select the closest starter theme from `assets/themes/` (`editorial-paper.css`, `swiss-ink.css`, `midnight-slate.css`, or `gallery-minimal.css`) and adjust only its CSS custom properties (`tokens.css`) to match the subject.
- **Keep style tweaks token-only**: When the user asks to refine color, mood, density, or typography later, edit `tokens.css` rather than rewriting template HTML.

### Step 2: Plan Editorial Pacing and Structured Content (`deck.json`)

- Decompose the content into a focused sequence (typically 1 cover + 3 to 6 content cards, one clear point per card).
- Map each card to one of the 5 master layouts in `assets/templates/deck-shell.html`:
  - `cover`: High-impact opening card with oversized headline, concise subtitle (under 28 Chinese characters), and optional focal visual slot.
  - `insight`: Single-thesis quote, takeaway, or bold statistic with generous negative space.
  - `checklist`: 3 to 5 parallel steps or takeaways in a clean auto-layout vertical stack.
  - `comparison`: High-contrast 2-column A vs B or scorecard table using `tabular-nums`.
  - `split-visual`: Asymmetric copy + custom visual slot (for an inline SVG diagram, AntV Infographic SVG, or generated illustration).
- Choose the target aspect ratio (`3:4` for 1080x1440 vertical, `16:9` for 1920x1080 horizontal, `1:1` for 1080x1080 square).

### Step 3: Enforce Anti-Slop and CJK Typography Guardrails

Before rendering, verify every card against `references/design-system-and-cjk.md`:

- Limit each deck to at most 2 font families and 3 body font-size steps.
- For Chinese (CJK) text: keep body `line-height` between `1.68` and `1.82`, keep heading `letter-spacing` at `0` or slightly positive (never negative tracking), avoid fake CSS italics, and apply `line-break: strict`.
- Eliminate AI slop: no pre-heading `.eyebrow` kickers, no decorative non-interactive pill badges/tags, no nested card-in-card borders, no fake `LIVE` dots, and no hollow buzzword filler.
- Keep whitespace generous (at least 25% to 35% breathing room on every card); if a card feels crowded, split it into two cards rather than shrinking body text below the readable floor.

### Step 4: Render Programmatically and Pass the DOM QA Gate

Run the bundled Playwright renderer to generate 2x retina PNGs and execute automated DOM checks (overflow, safe-margin clipping, minimum font size, broken images):

```bash
node scripts/render_cards.mjs --deck deck.json --theme tokens.css --out out/
```

- If any card fails a DOM check (such as vertical overflow or clipped text), fix the copy length, token spacing, or card split and re-render until all cards pass with zero errors.

### Step 5: Visual Screenshot Self-Critique (Mandatory)

- Open and visually inspect every rendered PNG in `out/` before delivering to the user.
- Check: clear single focal point per card, balanced margins, zero awkward Chinese orphan characters or punctuation collisions, strong figure-ground contrast, and consistent visual rhythm across the whole deck.
- Apply all visual fixes in one focused pass, re-render, and deliver the final PNGs alongside `DESIGN.md` and `tokens.css` so the user can reuse or fine-tune the style effortlessly.

## Gotchas

- Never use a text-to-image model to render dense Chinese paragraphs; use HTML/CSS via `render_cards.mjs` for crisp typography, and reserve image generation strictly for the `visual` slot inside `cover` or `split-visual` cards.
- Never copy English frontend negative letter-spacing (`-0.03em`) or tight `0.95` line-height onto Chinese titles; it causes CJK glyph crowding and vertical collisions.
- When running Playwright on macOS, prefer `channel: 'chromium'` with `deviceScaleFactor: 2` for consistent font hinting and sharp mobile text.
