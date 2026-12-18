---
name: ebook-catalogue-layout
description: Lays out an ebook, product catalogue or lookbook for print PDF and digital (EPUB or tagged PDF): grid, styles, covers, page counts, image handling and export. Use when the user asks for a product catalogue, price list layout, ebook, lead-magnet PDF, lookbook, EPUB, 'turn this into a catalogue' or a print-ready multi-page PDF.
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Ebook and catalogue layout

You get a consistent multi-page document built from styles and a grid, exported for the right channel: print PDF with bleed, screen PDF that is light and tagged, or EPUB. The standard: one source of truth for styles, images at suitable resolution, and an export that was opened and checked page by page.

## Intake

| Question | Default |
|---|---|
| Print, screen or both? | Both: print PDF plus screen PDF |
| Page size and page count? | A4 or US Letter, multiple of 4 for print |
| Content ready (text, images, prices)? | Ask; do not invent products or prices |
| Reflowable (ebook readers) or fixed layout? | Reflowable EPUB for text-heavy; fixed layout/PDF for image-heavy catalogues |
| Brand kit? | Use `brand-identity-kit` output or ask for colours and fonts |
| Update frequency? | Occasional; build from a data file if prices change often |

## Output levels

## Output levels

- **quick**: grid, styles and three sample spreads.
- **standard** (default): full document, print and screen exports, preflight.
- **detailed**: standard plus a data-driven build (CSV to pages), index/TOC and alternate languages.
- **expert**: detailed plus tagged accessible PDF or EPUB with checked reading order and a style handbook for editors.
- **Audience:** `beginner` gets plain-language steps; `pro` gets specs and file settings; `client-ready` gets a presentation PDF plus the delivery folder.

## Workflow

1. **Structure:** cover, contents, sections, back cover. Sketch spreads; print page counts are multiples of 4 (saddle-stitch) or as the printer states.
2. **Grid and styles:** margins, columns (2 or 3 for catalogues), baseline, and named styles for heading, body, caption, price, SKU. Never format by hand.
3. **Images:** 300 ppi at final size for print, 150-200 ppi for screen; keep consistent crop ratios and shadows. Use `product-photo-editing` for cut-outs.
4. **Data-driven catalogue:** keep products in a CSV; generate pages from a template (HTML to PDF with `graphic-design-render-toolchain`, `scripts/render_html.sh`) so a price change is one edit.
5. **Print export:** PDF/X-compatible, bleed 3 mm, crop marks only if asked, fonts embedded, CMYK per the printer's profile; use `graphic-design-render-toolchain/scripts/pdf_to_cmyk.sh` and `print_page.py` where suited.
6. **Screen export:** RGB, images downsampled, bookmarks and links, document title and language set, tagged PDF for accessibility.
7. **EPUB:** EPUB 3.x; prefer reflowable for text; fixed layout only for design-heavy books and expect weaker accessibility (reading order, WCAG reflow). Validate with a validator before delivery.

## Quality bar

- [ ] All text uses styles; no manual spacing hacks.
- [ ] Print: 3 mm bleed, safe margin at least 5 mm inside trim, images 300 ppi at final size, fonts embedded.
- [ ] Screen PDF under a sensible size for email (state the MB), with working links and bookmarks.
- [ ] Prices, SKUs and units match the source data (spot-check 10 items).
- [ ] Body text 9 pt or larger in print, contrast at least 4.5:1.
- [ ] Reading order, headings and image alt text set for accessible outputs.
- [ ] EPUB passes the validator, or known fixed-layout limits are stated.

## Common mistakes

- **Hand-formatting each page.** One change then needs 80 edits; use styles and templates.
- **Low-resolution product shots.** They print soft; check ppi at final size.
- **Fixed-layout EPUB for a text book.** It does not reflow and fails accessibility; use reflowable.
- **Missing bleed or fonts.** The printer rejects the file; run preflight.
- **Prices typed twice.** They drift; use one data file.

## Verify before done

1. Export and open every page of each output; show 3 sample pages.
2. Run image and PDF checks (page size, fonts embedded, image ppi) and show the output.
3. Validate EPUB if produced and show the result.

## Handover

- Print PDF, screen PDF, EPUB (if asked), editable source and data file, style sheet, fonts list with licences.

## Examples

1. "Turn this spreadsheet of 60 products into a catalogue PDF." CSV-driven template, print and screen PDFs.
2. "Make my guide an ebook readers can open." Reflowable EPUB with TOC, validated.
3. "Design a 12-page lookbook for printing." Grid, spreads, bleed, preflight.

## References

- `references/sources.md`: EPUB accessibility notes, PDF/X and print references. No scripts here; use the render toolchain scripts, which are documented in that skill.
