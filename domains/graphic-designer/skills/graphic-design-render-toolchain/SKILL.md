---
name: graphic-design-render-toolchain
description: How an AI agent produces real graphic-design files with code and with design apps. It covers SVG and HTML/CSS design rendered to PNG or PDF with headless Chrome, print pages with bleed and crop marks, CMYK conversion with ICC profiles, image and PDF preflight, ImageMagick, Inkscape CLI and Ghostscript exports, and when to switch to Figma, Affinity, Illustrator, InDesign or Scribus. Use it whenever any design task (logo, card, poster, banner, social post, brochure, packaging, catalogue) needs files exported, rendered, converted to CMYK, checked for 300 dpi or made print-ready, or when the user asks "export this as PNG/PDF", "make it print-ready" or "render the design".
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: proven
  version: 1.0.1
  last_verified: 2026-12-18
---

# Graphic design render toolchain

The shared engine behind every graphic-designer skill. You get pixel-exact PNGs and PDFs from SVG or HTML/CSS sources, print pages with correct bleed, CMYK files with the printer's profile, and a preflight report that proves size, resolution, colour mode and fonts. HTML/CSS rendered to transparent PNGs with headless Chrome is the proven route: it was used for client title cards and ad frames. The print (CMYK/PDF) steps are researched and the scripts were tested on sample files.

## Intake

1. **Where will it be used?** Screen (social, web, slides) or print (which printer/press)? Default: screen → sRGB PNG/JPEG; print → PDF with 3 mm bleed.
2. **Exact size?** Pixels for screen, millimetres or inches of the trimmed piece for print. Default: the platform's or printer's template size; see `references/print-specs.md`.
3. **Which printer profile and file rules?** Default: ask; if no answer, PSO Coated v3 (FOGRA51) in Europe/Asia, GRACoL2013 (CRPC6) in North America, and send PDF with bleed, fonts embedded.
4. **Fonts?** Licensed files you can embed? Default: open-licence fonts (OFL) loaded from local files with `@font-face`, never system fonts.
5. **Editable source wanted?** Default: hand over the HTML/SVG source plus exports; if the client works in a design app, rebuild the final in that app (see `references/design-apps.md`).

## Output levels

- **quick:** one PNG or PDF render plus a screenshot check.
- **standard (default):** render + `preflight_image.py` report + a contact sheet of every size.
- **detailed:** adds CMYK conversion, soft proof, PDF font check, a print-spec sheet for the printer.
- **expert:** adds a final PDF/X-4 from a DTP app or a verified Ghostscript pass, a hard proof request, and a colour-managed workflow note.
- **Audience:** `beginner` explains bleed/CMYK in one line each; `pro` gives specs only; `client-ready` hands over named files and a one-page spec.

## Workflow

1. **Pick the source format** (decision guide):
   - Logos, icons, dielines, anything that must scale: **SVG** (hand-written or from a design app).
   - Layout with text (cards, posters, social, brochures, catalogues): **HTML/CSS** with `@page` for print. It gives real typography (kerning, hyphenation, `font-feature-settings`), grid and flexbox.
   - Photo work: **Pillow / ImageMagick** for batch, a pixel editor for hand retouching.
   - Long documents with print-grade CMYK, spot colours, PDF/X: build in a **DTP app** (InDesign, Affinity, Scribus) or render HTML, then convert (step 6).
2. **Fonts first.** Put `.woff2`/`.ttf` files next to the HTML and load them with `@font-face`. System and variable fonts become Type 3 fonts in Chrome PDFs (seen in testing). A static TTF embeds as CID TrueType.
3. **Print page skeleton:**
   `python3 scripts/print_page.py --trim 85x55 --bleed 3 --safe 4 --pages 2 --out card.html`
   This sets page = trim + 2 × bleed and adds trim/safe guides at `card.html#guides`. Add `--marks` only if the printer wants crop marks (adds a 6 mm slug).
4. **Render:**
   - PNG: `scripts/render_html.sh post.html post.png 1080 1350 1` (CSS px W H, scale). Use `TRANSPARENT=1` for overlays. Scale 2 gives a retina or 2× master.
   - PDF: `scripts/render_html.sh card.html card.pdf` (size from `@page`).
   - SVG → PNG/PDF/EPS: open the SVG in an HTML wrapper and render, or `scripts/svg_export.sh logo.svg out/` (Inkscape).
5. **Look at it.** Open every PNG (or a contact sheet) with your own eyes before saying anything is done: overflow, widows, clipped glyphs, contrast.
6. **Print colour:**
   - Raster art: `python3 scripts/to_cmyk.py art.png art.tif --profile <printer>.icc --dpi 300` (relative colorimetric + BPC; prints the max total ink).
   - Vector PDF: rebuild in a DTP app and export **PDF/X-4** with the printer's output intent (preferred), or `scripts/pdf_to_cmyk.sh in.pdf out.pdf <printer>.icc` (Ghostscript; syntax-checked only, so test first).
   - Many digital and online printers accept RGB PDFs and convert in their RIP. Ask before converting, since a double conversion dulls colour.
7. **Preflight:** `python3 scripts/preflight_image.py out.pdf --size-mm 91x61` or `... image.tif --size-mm 216x303 --cmyk --max-tac 300`. Fix every FAIL.
8. **Show it locally first.** Send PNG previews (with real text and fonts) for approval before any upload, print order or publish.

## Quality bar

- [ ] Screen files are sRGB with an exact pixel size; print files are at least 300 ppi at final size (line art 600+ or vector).
- [ ] Print PDF page = trim + bleed on every side (3 mm default; packaging often 3–5 mm). Backgrounds reach the bleed edge.
- [ ] Text and logos sit inside the safe zone (≥ 3–5 mm inside the trim for small items, 10 mm+ for A4 and up).
- [ ] All fonts embedded (`pdffonts`: emb = yes); no Type 3 fonts unless the printer accepts them.
- [ ] CMYK files carry the printer's ICC profile; total ink ≤ the printer's limit (often 300–340 % coated, ~260–300 % uncoated).
- [ ] Small black text is 100 K, not rich black or RGB black converted to four colours.
- [ ] No transparency in JPEGs; PNG only where alpha is needed.
- [ ] Previews approved by the user before any publish or print order.

## Common mistakes

- **Fonts swap or fall back silently.** Chrome renders before the web font loads, or uses a system font. Fix: local `@font-face` files plus `--virtual-time-budget` (the script waits 3 s), then check the PDF with `pdffonts`.
- **zsh doesn't word-split variables**, so `--window-size=$SIZE` breaks into a tiny render. Pass `"--window-size=$W,$H"` as one argument (done in `render_html.sh`).
- **Page size is off by a pixel or two.** Chrome rounds to points: a 61 mm page came out 61.05 mm in testing. That's within tolerance, but don't stack sub-millimetre artwork on the trim.
- **RGB black (#000) converted to CMYK** becomes ~290 % rich black and blurs small text. Use 100 K text in the DTP stage, or a dark grey that you accept as four colours for big type only.
- **"300 dpi" metadata on a 72 ppi-sized image.** Printers count pixels. Check effective ppi at final size (`preflight_image.py` does this).
- **Converting CMYK → RGB → CMYK** shifts colours each time. Keep RGB masters and convert once, at the end, to the printer's profile.
- **Using a generic OS CMYK profile for production.** It's fine for soft proofs only. Use the profile the printer names.
- **`-dPDFSETTINGS=/prepress` as "best quality"**: Ghostscript's docs say it isn't. Leave it unset.

## Verify before done

Run and show the output:
```bash
python3 scripts/preflight_image.py <every deliverable> [--size-mm WxH | --px WxH] [--cmyk]
pdffonts out.pdf && pdfinfo out.pdf | grep "Page size"
```
Then open the PNG previews or a contact sheet and check them against the intake: size, text spelled right, fonts right, safe zones, colour. Write "PASS" only with this proof.

## Handover

- `source/` (HTML/CSS/SVG + fonts + images), `exports/` named `<brand>-<item>-<size>.<ext>`, `print/` (PDF with bleed, CMYK TIFFs), `preflight.txt`, and a one-page spec: size, bleed, profile, fonts and licence, colours (HEX/RGB/CMYK/Pantone).

## Examples

- "Export this HTML poster as a print-ready A3 PDF with 3 mm bleed." → A 303 × 426 mm PDF, fonts embedded, preflight PASS, PNG preview.
- "Render these 6 social posts at 1080×1350 and check them." → 6 PNGs, exact pixel size, a contact sheet, a preflight log.
- "Convert my artwork to CMYK for the printer, they use FOGRA51." → A CMYK TIFF with PSO Coated v3 embedded, a total-ink report, and a soft-proof note.
- "Why does my PDF text look blurry at the printer?" → A diagnosis: rich black, Type 3 fonts or low ppi, with fixes.

## References

- `references/code-tools.md`: command recipes for Chrome, Pillow, ImageMagick 7, Inkscape 1.4, Ghostscript, rembg and SVG. Read it when scripting a render or conversion.
- `references/print-specs.md`: bleed, safe zones, ppi, paper sizes, ICC profiles, total ink, rich black, overprint, PDF/X. Read it for any print job.
- `references/design-apps.md`: when and how to use Figma, Penpot, Affinity, Illustrator, InDesign, Photoshop, Inkscape, Scribus, GIMP and Canva. Read it when the user works in an app or needs PDF/X.
- `references/sources.md`: URLs behind every fact.
