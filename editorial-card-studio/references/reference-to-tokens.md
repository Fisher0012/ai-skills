# Reference-to-Tokens Protocol (Image or URL -> DESIGN.md + tokens.css)

Use this 4-step workflow whenever the user wants to borrow the visual style of 1 to 2 reference images (or a reference webpage) and make precise adjustments without rewriting templates.

## Step 1: Measure Objective Color & Contrast (Never Guess Hex by Eye)

- **For static reference images** (screenshots, Xiaohongshu posts, magazine pages, posters):
  Run the bundled deterministic extractor:
  ```bash
  python3 scripts/extract_palette.py <path/to/reference.png> --json
  ```
  It outputs:
  - Canvas aspect ratio and detected mode (`light` vs `dark`).
  - Top quantized palette hex colors with pixel coverage ratios.
  - Suggested semantic mapping (`bg_canvas`, `bg_surface`, `ink_primary`, `ink_muted`, `accent`) with verified WCAG AA contrast ratios.
- **For live reference websites**: If `dembrandt` MCP or browser inspection is available, extract computed styles directly; otherwise capture a full-resolution screenshot and run `extract_palette.py`.

## Step 2: Inspect Structural Rhythm & Editorial Mood Visually

Look at the reference image and record 5 concrete observations (do not copy proprietary logos or copyrighted artwork):

1. **Surface & Framing**: Flat matte paper, crisp hairline grid, subtle tinted cards, or full-bleed dark editorial?
2. **Typography Mood**: Classic editorial serif headlines + clean sans body, geometric bold sans throughout, or high-contrast condensed display?
3. **Density & Whitespace**: Airy gallery (~35%+ whitespace), balanced editorial (~25–30%), or structured data card (~20%)?
4. **Accent Restraint**: Single sharp accent color used sparingly (under 10% area), or bold color-blocking?
5. **Corner & Divider Geometry**: Sharp architectural (`0px`–`4px`), refined editorial (`8px`–`12px`), or soft modern (`16px`–`20px`)?

## Step 3: Write `DESIGN.md` and `tokens.css`

Produce two lightweight files in the current project folder:

1. **`DESIGN.md`** (human-readable 1-page spec):
   - Source reference summary & intended brand mood.
   - Color roles (hex + usage rule + contrast ratio).
   - CJK + Latin font pairing and 3-size body scale.
   - Grid, padding, radius, and anti-pattern constraints.
2. **`tokens.css`** (machine-applied CSS custom properties overriding `assets/templates/deck-shell.html`):

```css
:root {
  /* Palette */
  --bg-canvas: #F7F5F0;
  --bg-surface: #FFFFFF;
  --ink-primary: #18181B;
  --ink-secondary: #3F3F46;
  --ink-muted: #6B6B73;
  --accent: #C83E2B;
  --accent-soft: rgba(200, 62, 43, 0.10);
  --border-subtle: rgba(24, 24, 27, 0.12);

  /* Typography */
  --font-display: "Songti SC", "Noto Serif SC", "Source Han Serif SC", Georgia, serif;
  --font-body: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", sans-serif;
  --fs-cover: 84px;
  --fs-h2: 50px;
  --fs-body: 32px;
  --fs-meta: 24px;
  --lh-cover: 1.22;
  --lh-h2: 1.35;
  --lh-body: 1.75;

  /* Geometry & Rhythm */
  --pad-x: 76px;
  --pad-y: 80px;
  --gap-section: 44px;
  --gap-item: 26px;
  --radius-card: 12px;
  --border-w: 1px;
}
```

## Step 4: Fine-Tune via Tokens Only

When the user asks for adjustments ("换冷一点的底色", "标题更有杂志感", "留白再大一点", "主色换成深绿"), modify **only** the corresponding variables in `tokens.css` and update `DESIGN.md`, then re-run `render_cards.mjs`. Keep master HTML templates untouched.
