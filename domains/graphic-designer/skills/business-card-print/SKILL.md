---
name: business-card-print
description: Designs print-ready visiting cards (business cards), single or double sided, for any printer. It covers the correct trim size per country, 3 mm bleed, safe zone, 300 ppi images, CMYK with the printer's ICC profile, 100 K small text, embedded fonts, and finishes like spot UV, foil, rounded corners and letterpress, with a PDF the printer accepts first time. Use it when the user asks for a "business card", "visiting card", "name card", "print-ready card", "card with bleed", "cards for my team" or "make my card CMYK".
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Business / visiting card (print-ready)

A card that reads in 3 seconds, matches the brand, and passes the printer's preflight: correct trim, 3 mm bleed, everything important inside the safe zone, fonts embedded, CMYK when asked, 300 ppi images, and finish layers as separate spot files. It's built as HTML/CSS (or SVG) and rendered to PDF, or built in a DTP app when the printer needs PDF/X.

## Intake

1. **Printer or service, and their template/spec?** Default: ask for the spec sheet; otherwise use 3 mm bleed and a PDF with bleed and no marks.
2. **Country or size?** Default: 85×55 mm (Europe), 3.5×2 in (US/Canada), 90×55 mm (AU/IN common), 91×55 mm (JP). Confirm with the template.
3. **Content per person:** name, role, phone, email, website, address, QR? Default: name, role, phone, email, website. A QR code only if it points to something useful (vCard or booking).
4. **Sides and finish:** 1 or 2 sides; matte or soft-touch, spot UV, foil, rounded corners, thickness? Default: 2 sides, matte 350–400 gsm, no special finish.
5. **Brand assets:** logo SVG, colours (CMYK or Pantone values?), fonts with a print licence. Default: ask; colours converted with the printer's profile.
6. **How many people?** Default: build one, approve it, then generate the rest from a CSV.

## Output levels

- **quick:** a front and back PNG preview and a PDF with bleed.
- **standard (default):** 2 layout options as previews, then the chosen one as a print PDF, preflight log and a one-line spec for the printer.
- **detailed:** adds the CMYK version with the printer's profile, finish masks (spot UV/foil) as separate PDFs, and a team batch from CSV.
- **expert:** adds PDF/X-4 from a DTP app, a soft proof, a paper and finish recommendation, and a hard-proof request.
- **Audience:** `beginner` explains bleed and safe zone with a picture (`#guides` view); `pro` gives specs only; `client-ready` gives named files and the spec sheet.

## Workflow

1. **Skeleton:** `python3 ../graphic-design-render-toolchain/scripts/print_page.py --trim 85x55 --bleed 3 --safe 4 --pages 2 --out card.html`, or copy `examples/card.html` (a finished 2-sided sample).
2. **Typography:**
   - name 9–12 pt, role 7–8 pt, contact text **7 pt minimum** (6 pt only for heavy sans on coated stock)
   - 1 typeface, 2 weights max
   - line height 1.3–1.5
   - load fonts from local files (`@font-face`)
3. **Layout:**
   - one clear hierarchy (name → role → how to reach)
   - align everything to one grid edge
   - leave 30–40 % empty space
   - full-bleed colour or photos extend to the bleed edge
   - no borders within ~5 mm of the trim (cutting tolerance shows)
4. **Preview** with real names and real fonts: `render_html.sh card.html card-front.png 344 231 3` and open `card.html#guides` to show the trim and safe zone. Get approval locally before any order.
5. **Print PDF:** `render_html.sh card.html card.pdf`. Check: `preflight_image.py card.pdf --size-mm 91x61`.
6. **Colour for offset or a printer that wants CMYK:** rebuild or export in a DTP app with the printer's profile, small text 100 K, brand colour as an agreed CMYK or Pantone value. For digital printers that accept RGB, send the RGB PDF and say so.
7. **Finishes:** make one extra page per finish (spot UV, foil, emboss), 100 % of a named spot colour (`SpotUV`, `Foil`), vector only, exactly aligned. Foil and letterpress lines ≥ 0.3 mm, gaps ≥ 0.3 mm (ask the printer).
8. **Team batch:** keep the data in `people.csv`, generate one HTML per row with a small script (template plus the values), render, and preflight each file. Proofread every name and number against the CSV.

## Quality bar

- [ ] PDF page = trim + 3 mm bleed each side (e.g. 91 × 61 mm), one page per side, front first.
- [ ] All text and logos ≥ 4 mm inside the trim; no frame lines near the edge.
- [ ] Contact text ≥ 7 pt; contrast at least WCAG AA-like (4.5:1) for small text, because cards are read in poor light.
- [ ] Fonts embedded (`pdffonts`: all "yes"); no Type 3 fonts if the printer forbids them.
- [ ] Images ≥ 300 ppi at final size; logo vector.
- [ ] CMYK with the named profile when the printer asks; small text 100 K; total ink under the printer's limit.
- [ ] Finish masks are separate, vector, 100 % spot, aligned.
- [ ] QR codes scan from 20 cm on a phone, ≥ 15 mm with a 4-module quiet zone, dark on light.
- [ ] Every name, phone and email checked character by character against the source.

## Common mistakes

- **Text in the bleed or on the trim.** Cutting drifts ±1 mm, so a letter gets clipped. Fix: the safe zone of 4 mm, checked with `#guides`.
- **Thin borders around the card** show uneven widths after cutting. Fix: drop them, or move them ≥ 5 mm in.
- **Rich black or RGB black small text** blurs from misregistration. Fix: 100 K in the CMYK stage.
- **Grey text at 6 pt on uncoated stock** fills in and disappears. Fix: 7 pt+, darker grey (≥ 60 % K), sans serif.
- **Low-resolution logo from the website** (a 200 px PNG). Fix: get the SVG or redraw it.
- **Wrong size per country.** A US card doesn't fit EU holders and the reverse. Fix: use the printer's template size.
- **Phone format** without a country code for international clients. Fix: `+CC` and spaced groups.
- **QR to a page that will move** (a campaign URL). Fix: point to a stable URL you control, or a vCard.

## Verify before done

```bash
python3 ../graphic-design-render-toolchain/scripts/preflight_image.py card.pdf --size-mm 91x61
pdffonts card.pdf
```
- Render both sides at 3× and look: clipping, alignment, spelling.
- Scan the QR with a phone or a decoder (`zbarimg` if installed).
- Proofread against the intake list.

## Handover

`card.pdf` (print, with bleed), `card-front.png` and `card-back.png` (previews), finish masks (`card-spotuv.pdf`), the source HTML/SVG and fonts, `preflight.txt`, and a printer note: "85×55 mm trim, 3 mm bleed included, 2 sides, 350 gsm matte, CMYK <profile> / RGB, finish: …".

## Examples

- "Design a double-sided visiting card for my architecture firm, minimal, 85×55." → 2 layout previews, then a 91×61 mm 2-page PDF with preflight PASS.
- "Make cards for our 12 staff from this spreadsheet." → 12 PDFs from a CSV, each preflighted, plus one contact sheet for proofreading.
- "My printer says my card has no bleed, fix it." → Art extended 3 mm past the trim, text moved inside the safe zone, a new PDF and a spec note.
- "Add gold foil to the logo on the back." → A main PDF plus a `Foil` spot mask PDF aligned to the logo, with minimum line widths checked.

## References

- `references/card-specs.md`: sizes by country, paper and finishes, QR and vCard, team batch script outline. Read it at intake and steps 7–8.
- `../graphic-design-render-toolchain/references/print-specs.md`: bleed, profiles, total ink, PDF/X.
- `references/sources.md`
