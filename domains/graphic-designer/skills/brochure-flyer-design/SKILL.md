---
name: brochure-flyer-design
description: Designs flyers, leaflets and folded brochures that are print-ready. It covers single and double-sided flyers (A5, A4, DL, US Letter), bi-fold, tri-fold (letter fold), Z-fold and gate fold with correct panel widths, and saddle-stitched booklets in multiples of 4 pages with creep. Files come with 3 mm bleed, fold and safe guides, 300 ppi images, CMYK when asked and embedded fonts, plus a digital PDF version. Use it when the user asks for a "flyer", "leaflet", "pamphlet", "brochure", "tri-fold", "bi-fold", "menu card", "handout", "company brochure", "booklet" or "print brochure for my business".
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Flyers and folded brochures

A flyer sells one thing fast. A brochure guides the reader panel by panel in the order they unfold it. You get correct panel geometry (the fold-in panel is narrower), a content plan per panel, print PDFs in the imposition the printer wants, and a screen PDF for email and web.

## Intake

1. **Format?** Flyer (A5/A4/DL/Letter), bi-fold, tri-fold, Z-fold, gate fold or booklet (pages)? Default: A4 tri-fold for services, A5 flyer for events or offers.
2. **Goal and the single action?** Default: one CTA (call, visit, scan, book).
3. **Content:** headline, sections, offers, contact, map, photos? Default: ask for the copy; draft it if asked, and mark it for client approval.
4. **Printer, paper and imposition:** does the printer want single pages or spreads, and inside/outside as 2 pages? Default: printer-template; otherwise for folds, 2 pages (outside, inside) as flat sheets with fold guides; for booklets, single pages in reading order.
5. **Colour:** CMYK profile or RGB accepted? Default: ask; RGB PDF for digital print if accepted.
6. **Distribution:** handed out, mailed (postal rules), racks (top third visible in DL racks)? Default: handout.

## Output levels

- **quick:** a single-sided flyer, PNG preview plus print PDF.
- **standard (default):** a folded brochure or 2-sided flyer with a panel plan, mock-up preview, print PDF and screen PDF.
- **detailed:** adds CMYK conversion, a folding dummy PDF (print, fold, check), and a copy deck with word counts per panel.
- **expert:** adds a booklet with creep, a variable-data version (names or offers) and a mailing-compliant version (check the postal operator's rules).
- **Audience:** `beginner` gets a folding diagram; `pro` gets the panel widths; `client-ready` gets mock-ups and files.

## Workflow

1. **Pick geometry** from `references/folds.md`. A4 tri-fold (letter fold): outside sheet panels, left to right, **97 | 100 | 100 mm** (the 97 mm panel folds in); inside **100 | 100 | 97 mm**. Each panel gets its own safe margin of ≥ 5 mm from every fold and trim.
2. **Panel plan** (tri-fold reading order):
   - outside right = cover (hook + logo)
   - outside left (fold-in, seen first when the cover opens) = teaser or problem
   - outside middle = back (contact, map, CTA)
   - inside three panels = the story: benefits → proof → offer/CTA
   Write the copy per panel in `copy.md` with word limits (~60–90 words per panel at 9–10 pt).
3. **Build** in HTML: one `.page` per sheet side, panels as absolutely positioned boxes with exact mm widths, fold guides on a non-printing layer (shown only with `#guides`). Skeleton: `print_page.py --trim 297x210 --bleed 3 --safe 5 --pages 2`.
4. **Type:** body 9–11 pt, headings 14–24 pt, cover headline 24–48 pt. Line length 45–75 characters. One family, two weights.
5. **Images:** ≥ 300 ppi at placed size. Don't put faces or text across a fold. Let photos run into the bleed only on outer edges.
6. **Preview:** a flat render plus a folded mock-up (render each panel as its own PNG and arrange them as the reader sees them). Show it with real copy; get approval locally.
7. **Print PDF + preflight;** CMYK via a DTP app or `pdf_to_cmyk.sh` when required. Also export a **screen PDF** with panels in reading order (single pages) for email.
8. **Booklets:** page count is a multiple of 4. Ask the printer whether they apply creep; if you must, shift inner pages towards the spine by up to the paper thickness × (number of sheets ÷ 2).

## Quality bar

- [ ] Panel widths match the fold type (the fold-in panel 2–3 mm narrower for letter folds); sheet = sum of panels.
- [ ] ≥ 5 mm safe margin from every fold and trim; nothing important crossing a fold.
- [ ] Reading order works when folded (test with a printed dummy or the folded mock-up).
- [ ] Body text ≥ 9 pt, contrast ≥ 4.5:1, line length ≤ 75 characters.
- [ ] Images ≥ 300 ppi; fonts embedded; bleed on all outer edges.
- [ ] One clear CTA with complete contact details, proofread.
- [ ] Booklet page count divisible by 4; creep handled (by the printer or the file).
- [ ] Screen PDF in reading order, bookmarks or links working.

## Common mistakes

- **Three equal panels on a tri-fold.** The fold-in panel buckles or sticks out. Fix: make it 2–3 mm narrower.
- **Wrong panel order.** The cover ends up on the inside. Fix: follow the panel plan, and print and fold a dummy.
- **Text across folds** cracks or becomes unreadable. Fix: a per-panel safe zone.
- **Thick stock without scoring** cracks along the fold. Fix: ask for creasing above ~170 gsm.
- **Booklet with 10 pages.** It can't be saddle-stitched. Fix: 8 or 12 pages; add or cut content.
- **Mailing without checking postal rules** (size, address area, weight). Fix: get the postal operator's spec before designing.

## Verify before done

```bash
python3 ../graphic-design-render-toolchain/scripts/preflight_image.py brochure.pdf --size-mm 303x216
pdffonts brochure.pdf
```
- Render the guides view (`#guides`) and check every panel edge against `references/folds.md`.
- Make the folded mock-up (or print and fold at 100 %) and read it in folding order.
- Proofread `copy.md` against the render.

## Handover

`brochure-print.pdf` (2 pages, bleed, flat), `brochure-screen.pdf` (reading order), mock-up PNGs, `copy.md`, source and fonts, `preflight.txt`, and a printer note (flat size, fold type and direction, paper, scoring, quantity, colour).

## Examples

- "Design a tri-fold brochure for our physiotherapy clinic, A4." → A panel plan, correct 97/100/100 mm geometry, mock-up, print and screen PDFs.
- "A5 double-sided flyer for a weekend sale." → A front hook with offer, a back with details and map, a print PDF with bleed.
- "12-page product booklet, saddle stitched." → Single pages in order, a creep note for the printer, cover plus 3 spreads previewed.
- "Restaurant menu as a Z-fold, DL size." → Equal-panel Z-fold, menu typography, a durable-stock note.

## References

- `references/folds.md`: panel widths for every fold type (A4 and US Letter), booklet rules, creep, postal notes. Read it at step 1.
- `../graphic-design-render-toolchain/references/print-specs.md`
- `references/sources.md`
