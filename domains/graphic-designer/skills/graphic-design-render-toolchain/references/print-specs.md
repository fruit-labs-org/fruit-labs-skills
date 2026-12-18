# Print specs every job needs

The printer's spec sheet beats this file. Ask for it first, and use their template when they have one.

## Geometry
| Term | Meaning | Default |
|---|---|---|
| Trim | finished size after cutting | from the brief |
| Bleed | art beyond the trim, cut away | 3 mm (1/8 in = 3.175 mm in the US); 5 mm for some packaging, large format per printer |
| Safe zone | keep text/logos inside | 3–5 mm (cards, flyers), 10–15 mm (A4+, brochures), more near folds and binding |
| Slug | area outside bleed for marks and notes | 6 mm when crop marks are needed |

- PDF page = trim + 2 × bleed, unless the printer wants crop marks (then trim + bleed + slug, with marks starting outside the bleed).
- Borders close to the trim show cutting tolerance (±1 mm is normal). Keep frames ≥ 5 mm inside, or drop them.

## Resolution
- Photos: 300 ppi at final size (240+ is acceptable for big posters viewed from a distance; large-format banners often 100–150 ppi at full size; ask).
- Line art or bitmap text: 600–1200 ppi, or keep it vector.
- Pixels needed = mm ÷ 25.4 × ppi. An 85 × 55 card plus 3 mm bleed (91 × 61 mm) at 300 ppi needs 1075 × 720 px.

## Common sizes (confirm with the printer's template)
- ISO A: A6 105×148, A5 148×210, A4 210×297, A3 297×420, A2 420×594, A1 594×841, A0 841×1189 mm.
- US: Letter 8.5×11 in, Tabloid 11×17 in; posters 18×24 and 24×36 in.
- Business cards: 85×55 mm (much of Europe), 3.5×2 in / 88.9×50.8 mm (US/Canada), 90×55 mm (Australia and others), 91×55 mm (Japan), 85.6×54 mm (ISO/IEC 7810 ID-1, card-wallet size).
- DL envelope/flyer 99×210 mm; tri-fold from A4 → 99 × 210 mm panels (the inside fold-in panel 2–3 mm narrower).

## Colour
- **Profiles (use the one the printer names):**
  - Europe/Asia coated offset: ISO Coated v2 (FOGRA39) is still common. PSO Coated v3 (FOGRA51) is its successor and accounts for optical brighteners. Uncoated: PSO Uncoated v3 (FOGRA52).
  - North America: GRACoL2013 (CRPC6) for coated, SWOP for publication.
  - Mixing a FOGRA51 proof with a FOGRA39 press shows shifts in blues, neutrals and greys.
- **Total area coverage (TAC):** sum of C+M+Y+K. Typical limits are 300–340 % for coated sheet-fed, 260–300 % for uncoated and lower for newsprint. The profile sets it during conversion.
- **Rich black for large areas:** e.g. C60 M40 Y40 K100 (ask; keep it under the TAC). **Text below ~12 pt: 100 K only**, so registration can't blur it.
- **Overprint:** black text is usually set to overprint (no knockout gaps). White must never be set to overprint, because it disappears.
- **Spot colours (Pantone):** only if the job is printed with spot inks, or to tell the printer which colour to match. Keep the spot name exact. For CMYK print, use the Pantone bridge CMYK values and expect differences on screen and paper.
- RGB brand colours that are very saturated (bright greens, blues, oranges) fall out of CMYK gamut. Soft-proof them and agree on a CMYK value with the client.

## PDF for print
- Best: **PDF/X-4** (keeps live transparency, ICC-based, fonts embedded) from InDesign, Affinity, Illustrator or Scribus. Use PDF/X-1a only if the printer insists (it flattens to CMYK).
- Fonts embedded, images at or above the needed ppi, no RGB if the printer wants CMYK, no hairlines under 0.25 pt, no hidden layers or comments.
- Name files clearly: `<brand>_<item>_<trim>mm_<bleed>bleed_<CMYK-profile>_v<NN>.pdf`.

## Paper and finish notes
- Weight: flyers 130–170 gsm, posters 150–200 gsm, cards 300–450 gsm, packaging board e.g. 300–400 gsm SBS (ask the converter).
- Finishes: matte or gloss lamination, spot UV, foil and emboss each need a **separate vector mask file or spot layer** that aligns exactly with the art, 100 % of a named spot colour.
- Coated and uncoated stock print the same CMYK very differently. Proof on the real stock for colour-critical work.
