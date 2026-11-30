#!/usr/bin/env node
/**
 * Deterministic Playwright Card Renderer & 6-Rule DOM QA Gate
 * Usage:
 *   node scripts/render_cards.mjs --deck deck.json --theme assets/themes/editorial-paper.css --out out/
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const TEMPLATE_PATH = path.resolve(__dirname, "../assets/templates/deck-shell.html");

const RATIO_PRESETS = {
  "3:4": { width: 1080, height: 1440 },
  "16:9": { width: 1920, height: 1080 },
  "1:1": { width: 1080, height: 1080 },
};

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    const key = argv[i];
    if (key.startsWith("--")) {
      args[key.slice(2)] = argv[i + 1];
      i++;
    }
  }
  if (!args.deck || !args.out) {
    console.error("Usage: node render_cards.mjs --deck <deck.json> [--theme <tokens.css>] --out <out_dir>");
    process.exit(1);
  }
  return args;
}

async function loadPlaywright() {
  try {
    return await import("playwright");
  } catch {
    console.error("Playwright not found. Install with: npm install -D playwright && npx playwright install chromium");
    process.exit(1);
  }
}

async function main() {
  const args = parseArgs(process.argv);
  const deckPath = path.resolve(args.deck);
  const outDir = path.resolve(args.out);
  const deck = JSON.parse(fs.readFileSync(deckPath, "utf-8"));
  const themeCss = args.theme ? fs.readFileSync(path.resolve(args.theme), "utf-8") : "";
  const templateHtml = fs.readFileSync(TEMPLATE_PATH, "utf-8");

  const ratioKey = deck.ratio || "3:4";
  const viewport = RATIO_PRESETS[ratioKey] || RATIO_PRESETS["3:4"];
  fs.mkdirSync(outDir, { recursive: true });

  const { chromium } = await loadPlaywright();
  const browser = await chromium.launch({ channel: "chromium" }).catch(() => chromium.launch());
  const context = await browser.newContext({
    viewport,
    deviceScaleFactor: 2,
  });

  const qaReport = { ratio: ratioKey, viewport, passed: true, cards: [] };

  try {
    const cards = deck.cards || [];
    for (let idx = 0; idx < cards.length; idx++) {
      const card = cards[idx];
      const page = await context.newPage();

      // Inject theme CSS and single-card payload into the master template
      const html = templateHtml
        .replace("/*__THEME_CSS__*/", themeCss)
        .replace("__CARD_JSON__", JSON.stringify({ meta: deck.meta || {}, ratio: ratioKey, index: idx + 1, total: cards.length, card }));

      await page.setContent(html, { waitUntil: "networkidle" });
      await page.evaluate(() => document.fonts.ready);

      // Run 6-rule deterministic DOM QA Gate
      const qa = await page.evaluate(({ w, h }) => {
        const errors = [];
        const warnings = [];
        const root = document.querySelector(".card-canvas");
        if (!root) return { errors: ["Missing .card-canvas root"], warnings };

        // Rule 1: Vertical & horizontal overflow check
        if (root.scrollHeight > h + 2) {
          errors.push(`Vertical overflow: scrollHeight ${root.scrollHeight}px > canvas ${h}px`);
        }
        if (root.scrollWidth > w + 2) {
          errors.push(`Horizontal overflow: scrollWidth ${root.scrollWidth}px > canvas ${w}px`);
        }

        // Rule 2: Safe-margin clipping check on primary content blocks
        const rootRect = root.getBoundingClientRect();
        const blocks = root.querySelectorAll("h1, h2, h3, p, li, table, .visual-slot");
        for (const el of blocks) {
          const r = el.getBoundingClientRect();
          if (r.width === 0 || r.height === 0) continue;
          if (r.right > rootRect.right - 20 || r.bottom > rootRect.bottom - 20) {
            errors.push(`Element clipped near edge: <${el.tagName.toLowerCase()}> "${(el.textContent || "").trim().slice(0, 20)}"`);
            break;
          }
        }

        // Rule 3: Readable font-size floor (>= 24px on 1080px+ canvas)
        const textEls = root.querySelectorAll("p, li, td, th");
        for (const el of textEls) {
          const fsPx = parseFloat(getComputedStyle(el).fontSize || "0");
          if (fsPx > 0 && fsPx < 24) {
            errors.push(`Text below readable floor (24px): ${fsPx}px on "${(el.textContent || "").trim().slice(0, 20)}"`);
            break;
          }
        }

        // Rule 4: Broken image detection
        const imgs = root.querySelectorAll("img");
        for (const img of imgs) {
          if (!img.complete || img.naturalWidth === 0) {
            errors.push(`Broken image: ${img.getAttribute("src")}`);
          }
        }

        // Rule 5: Anti-slop check (forbid negative CJK letter-spacing on headings)
        for (const hEl of root.querySelectorAll("h1, h2")) {
          const ls = parseFloat(getComputedStyle(hEl).letterSpacing || "0");
          if (!Number.isNaN(ls) && ls < -0.5 && /[\u4e00-\u9fff]/.test(hEl.textContent || "")) {
            warnings.push(`Negative letter-spacing (${ls}px) detected on CJK heading`);
          }
        }

        // Rule 6: Empty card check
        if ((root.textContent || "").trim().length === 0 && imgs.length === 0) {
          errors.push("Card rendered empty");
        }

        return { errors, warnings };
      }, { w: viewport.width, h: viewport.height });

      const outFile = path.join(outDir, `card-${String(idx + 1).padStart(2, "0")}-${card.layout || "card"}.png`);
      await page.screenshot({ path: outFile, type: "png" });
      await page.close();

      if (qa.errors.length > 0) qaReport.passed = false;
      qaReport.cards.push({ index: idx + 1, layout: card.layout, file: path.basename(outFile), ...qa });
    }
  } finally {
    await browser.close();
  }

  const reportPath = path.join(outDir, "qa-report.json");
  fs.writeFileSync(reportPath, JSON.stringify(qaReport, null, 2));

  if (!qaReport.passed) {
    console.error("❌ DOM QA Gate failed. Inspect qa-report.json and fix layout/copy:");
    for (const c of qaReport.cards) {
      if (c.errors.length) console.error(`  Card #${c.index} (${c.layout}):`, c.errors.join("; "));
    }
    process.exit(1);
  }
  console.log(`✅ Rendered ${qaReport.cards.length} cards to ${outDir} (all DOM QA checks passed).`);
}

main();
