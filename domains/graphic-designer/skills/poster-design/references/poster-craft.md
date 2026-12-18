# Poster craft

## Sizes and pages (3 mm bleed)
| Trim | Page with bleed | Safe margin |
|---|---|---|
| A4 210×297 | 216×303 | 10 mm |
| A3 297×420 | 303×426 | 12 mm |
| A2 420×594 | 426×600 | 15 mm |
| A1 594×841 | 600×847 | 20 mm |
| A0 841×1189 | 847×1195 | 25 mm |
| 18×24 in | 18.25×24.25 in | 0.5 in |
| 24×36 in | 24.25×36.25 in | 0.75 in |
ISO A sizes keep a 1:√2 ratio, so one design scales across A sizes (re-check type minimums at A4).

## Grids
- **12-column, 6 rows** at A3: flexible for asymmetric layouts. Snap the headline to the columns.
- **Modular (e.g. 4×6 modules):** for information-heavy posters (conferences).
- **Baseline grid** for details text: 14–16 pt leading at A3.
- Asymmetry plus big white space reads modern; a centred axis reads formal or classic.

## Type scale (A3 starting values)
| Level | Size | Notes |
|---|---|---|
| Hook headline | 72–160 pt | tighten tracking −1 to −3 %; thin weights only if very large |
| Subhead | 24–36 pt | |
| Details | 12–16 pt | medium weight for distance |
| Legal/logos | 7–9 pt | still ≥ 4.5:1 contrast |
Multiply by ~1.4 per A-size step up.

## Distance check
- Viewing distance (m) ≈ letter height (mm) ÷ 25 for comfortable reading (sign rule of thumb).
- Preview at 10 % zoom ≈ the view from far away. The hook must still read; details may not.

## Image treatments for series
- Duotone (2 brand colours mapped to shadows and highlights): CSS `filter: grayscale(1)` + `mix-blend-mode`, or Pillow `ImageOps.colorize`.
- Halftone or grain overlay for a print feel; keep grain subtle (2–4 % opacity) so the RIP doesn't band.
- High-contrast black and white with one colour block.
- Cut-out subject breaking the grid or overlapping the headline adds depth.

## Series systems
Fix the grid, the type, the logo position and the colour logic. Vary the hero image and one accent colour per poster. Make a 3-up contact sheet to check them as a set.

## Riso / spot-colour posters
- Each ink is a separate greyscale layer (spot channel). Design with 2–3 inks with overprint mixing in mind.
- Export each layer as a 600 ppi greyscale TIFF or a separate PDF page named by ink. Riso registration drifts by ~1 mm, so avoid fine traps.
