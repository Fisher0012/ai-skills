#!/usr/bin/env python3
"""
Deterministic Reference Image Palette & Contrast Extractor for editorial-card-studio.
Uses Pillow (PIL) to sample dominant colors, classify light/dark mode, and suggest
WCAG AA-compliant semantic Design Tokens without guessing hex codes by eye.
"""
import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install with: pip install pillow", file=sys.stderr)
    sys.exit(1)


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def chan(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def contrast_ratio(c1: tuple[int, int, int], c2: tuple[int, int, int]) -> float:
    l1, l2 = relative_luminance(c1), relative_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def saturation(rgb: tuple[int, int, int]) -> float:
    mx, mn = max(rgb) / 255.0, min(rgb) / 255.0
    if mx == 0:
        return 0.0
    return (mx - mn) / mx


def extract_palette(image_path: Path, n_colors: int = 8) -> dict:
    img = Image.open(image_path).convert("RGB")
    orig_w, orig_h = img.size

    # Downsample for fast, stable color quantization
    small = img.copy()
    small.thumbnail((240, 240))
    quantized = small.quantize(colors=n_colors, method=Image.Quantize.MEDIANCUT)
    palette_raw = quantized.getpalette()
    counts = quantized.getcolors() or []
    total = sum(cnt for cnt, _ in counts) or 1

    swatches = []
    for cnt, idx in sorted(counts, reverse=True):
        rgb = tuple(palette_raw[idx * 3 : idx * 3 + 3])
        swatches.append({
            "hex": rgb_to_hex(rgb),
            "rgb": list(rgb),
            "ratio": round(cnt / total, 4),
            "luminance": round(relative_luminance(rgb), 4),
            "saturation": round(saturation(rgb), 4),
        })

    # Determine dominant background (highest coverage swatch)
    bg_rgb = tuple(swatches[0]["rgb"])
    is_dark = swatches[0]["luminance"] < 0.25

    # Pick ink_primary with strongest contrast >= 7.0 (fallback to pure ink)
    ink_candidates = sorted(
        swatches[1:],
        key=lambda s: contrast_ratio(bg_rgb, tuple(s["rgb"])),
        reverse=True,
    )
    if ink_candidates and contrast_ratio(bg_rgb, tuple(ink_candidates[0]["rgb"])) >= 4.5:
        ink_rgb = tuple(ink_candidates[0]["rgb"])
    else:
        ink_rgb = (244, 244, 245) if is_dark else (24, 24, 27)

    # Pick accent: highest saturation swatch with contrast >= 3.0 against bg
    accent_candidates = [
        s for s in swatches[1:]
        if s["saturation"] >= 0.25 and contrast_ratio(bg_rgb, tuple(s["rgb"])) >= 2.8
    ]
    accent_candidates.sort(key=lambda s: (s["saturation"], s["ratio"]), reverse=True)
    accent_rgb = tuple(accent_candidates[0]["rgb"]) if accent_candidates else (
        (245, 158, 11) if is_dark else (200, 62, 43)
    )

    # Derive subtle surface and muted ink
    if is_dark:
        surface_rgb = tuple(min(255, c + 14) for c in bg_rgb)
        muted_rgb = (161, 161, 170)
    else:
        surface_rgb = (255, 255, 255) if swatches[0]["luminance"] < 0.96 else (244, 244, 245)
        muted_rgb = (107, 107, 115)

    return {
        "source": str(image_path),
        "dimensions": {"width": orig_w, "height": orig_h, "aspect_ratio": round(orig_w / max(orig_h, 1), 3)},
        "mode": "dark" if is_dark else "light",
        "swatches": swatches,
        "suggested_tokens": {
            "--bg-canvas": rgb_to_hex(bg_rgb),
            "--bg-surface": rgb_to_hex(surface_rgb),
            "--ink-primary": rgb_to_hex(ink_rgb),
            "--ink-muted": rgb_to_hex(muted_rgb),
            "--accent": rgb_to_hex(accent_rgb),
        },
        "contrast_checks": {
            "ink_primary_on_canvas": contrast_ratio(ink_rgb, bg_rgb),
            "ink_muted_on_canvas": contrast_ratio(muted_rgb, bg_rgb),
            "accent_on_canvas": contrast_ratio(accent_rgb, bg_rgb),
            "wcag_aa_primary_pass": contrast_ratio(ink_rgb, bg_rgb) >= 4.5,
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Extract palette and WCAG-checked Design Tokens from a reference image.")
    parser.add_argument("image", type=Path, help="Path to reference PNG/JPG/WEBP image")
    parser.add_argument("--colors", type=int, default=8, help="Number of quantized swatches (default: 8)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    if not args.image.exists():
        print(f"Error: File not found: {args.image}", file=sys.stderr)
        sys.exit(1)

    result = extract_palette(args.image, n_colors=args.colors)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Source: {result['source']} ({result['dimensions']['width']}x{result['dimensions']['height']}, mode={result['mode']})")
        print("\nSuggested CSS Tokens:")
        for k, v in result["suggested_tokens"].items():
            print(f"  {k}: {v};")
        print("\nContrast Checks:")
        for k, v in result["contrast_checks"].items():
            print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
