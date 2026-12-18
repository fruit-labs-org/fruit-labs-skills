---
name: poster-design
description: Designs posters that work from across a room and up close, for events, products, films, campaigns, menus and notices. Print versions are A4–A0 or 18×24/24×36 in with bleed, 300 ppi images, CMYK when asked and fonts embedded; screen versions cover social and digital signage. It covers grid, type hierarchy, colour, image treatment and QR codes. Use it when the user asks for a "poster", "event poster", "movie poster", "A3/A2 poster", "flyer-style poster for a wall", "concert poster", "exhibition poster", "digital signage poster" or "print a poster for my shop".
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Poster design

A poster has a 3-second job: stop people with one strong image or headline, then reward a closer look with the details (what, when, where, how). You get a design that reads at 3 m, holds up at 30 cm, and exports print-ready (trim + bleed, ppi checked, fonts embedded), plus screen versions from the same source.

## Intake

1. **Purpose and the one thing people must remember?** Default: the event or product name plus its date or offer.
2. **Size and where it hangs?** Default: A3 (297×420 mm) for indoor walls, A2/A1 for venues, 24×36 in in the US; plus a 1080×1350 social version.
3. **Details block:** date, time, venue, price/free, URL/QR, organiser logos, legal lines? Default: ask; QR to a stable page.
4. **Style direction:** typographic, photographic, illustrative or Swiss grid? Default: typographic-led, with one hero image, simple and elegant.
5. **Printer and paper?** Default: digital print, 170 gsm silk, RGB PDF accepted; ask about CMYK.
6. **Assets and rights:** photos and illustrations licensed for print? Default: only supplied or properly licensed images.

## Output levels

- **quick:** one design, a PNG preview and a print PDF.
- **standard (default):** 2 directions as previews, then the chosen one as a print PDF with bleed, a social version, and a preflight log.
- **detailed:** adds sizes (A4/A3/A2), CMYK conversion, a QR test and a distance-readability check.
- **expert:** adds a poster series (3 variants on one system), a spot-colour or riso version, a large-format scale build and a printer hand-off sheet.
- **Audience:** `beginner` explains hierarchy and bleed; `pro` gives specs; `client-ready` gives the files and the print spec only.

## Workflow

1. **Content hierarchy** in `copy.md`:
   - level 1: the hook (image or 1–5 words)
   - level 2: what and when
   - level 3: where, how, price and URL/QR
   - level 4: logos and legal
   Cut anything that doesn't serve a level.
2. **Skeleton:** `print_page.py --trim 297x420 --bleed 3 --safe 12 --out poster.html` (for A3). Use a 12-column grid with ~10 mm gutters, or a modular grid. Margins ≥ 12 mm (A3) / 20 mm (A1).
3. **Type scale for distance:** the headline cap height is the readability driver. At A3, a headline of 60–120 pt is read at 3–6 m. Body/details 12–16 pt (A3), 18–24 pt (A1). Max 2 families, 3 sizes plus caption.
4. **Image:** one hero, cropped with intent (eyes, product detail). ≥ 300 ppi at print size, or 200+ for A1 and up, viewed from 1 m+. Apply a consistent treatment (duotone, grain, high-contrast black and white) for series.
5. **Two directions** (e.g. typographic vs. photographic), rendered as previews at 1080 px wide with real text. Show locally, get a choice.
6. **Print file:** `render_html.sh poster.html poster.pdf`, then preflight. CMYK via `to_cmyk.py` (raster art) or a DTP app (vector + text) when the printer asks.
7. **Derivatives:** social 1080×1350, story 1080×1920, digital signage 1080×1920 or 3840×2160 (sRGB), each re-laid out, not just cropped.

## Quality bar

- [ ] Squint test: one element dominates; the hierarchy reads in order at 3 m (view the preview at ~10 % size).
- [ ] Trim + bleed correct (A3 → 303×426 mm page); nothing key within 12 mm of the trim on A3 (20 mm on A1+).
- [ ] Images ≥ 300 ppi at final size (≥ 200 for A1+); vector logos.
- [ ] Fonts embedded, no Type 3; small text 100 K in CMYK files.
- [ ] Date, time, venue, price and URL proofread against the source; the weekday matches the date.
- [ ] QR ≥ 25 mm on A3 (bigger for viewing distance), quiet zone 4 modules, tested from 1 m.
- [ ] Contrast of details text ≥ 4.5:1.
- [ ] Image licences cover print use.

## Common mistakes

- **Everything big.** No hierarchy means no message. Fix: one dominant element and 3–4 levels of size.
- **Details in a tiny block** nobody can read from 2 m. Fix: details ≥ 12 pt at A3, high contrast.
- **Wrong weekday for a date.** Fix: compute it (`python3 -c "import datetime;print(datetime.date(2027,3,14).strftime('%A'))"`).
- **Web images printed at A2.** They come out soft and blocky. Fix: check effective ppi first; source high-resolution images or switch to typographic.
- **Text running into the trim.** Fix: the A3 safe zone of ≥ 12 mm.
- **A QR code pointing to a long URL** makes a dense code that fails at distance. Fix: a short stable URL, a bigger code, and a test from the real distance.

## Verify before done

```bash
python3 ../graphic-design-render-toolchain/scripts/preflight_image.py poster.pdf --size-mm 303x426
pdfimages -list poster.pdf   # check x-ppi/y-ppi of every image
```
- Look at the preview at full size and at ~10 % (distance simulation).
- Proofread every detail against `copy.md` and compute the weekday.

## Handover

`poster-A3-print.pdf` (bleed included), `poster-A3-preview.png`, social and signage versions, source HTML/SVG and fonts, `copy.md`, `preflight.txt`, and a printer note (size, bleed, paper, finish, quantity, RGB/CMYK).

## Examples

- "Design an A3 poster for our jazz night on 14 March, 8 pm, at the Loft." → 2 directions, then a 303×426 mm PDF, a social version and a QR test.
- "Minimal product poster for a shop window, A1." → Typographic plus product hero, 200+ ppi image check, a 20 mm safe zone.
- "Make a poster series of 3 for our exhibition." → One grid and treatment, 3 variants, consistent type, print PDFs.
- "Convert this poster to CMYK for offset." → A CMYK version with the named profile, a total-ink report and a soft-proof note.

## References

- `references/poster-craft.md`: grids, type scales by size, distance table, image treatments and series systems. Read it at steps 2–4.
- `../graphic-design-render-toolchain/references/print-specs.md`
- `references/sources.md`
