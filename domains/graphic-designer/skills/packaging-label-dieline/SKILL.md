---
name: packaging-label-dieline
description: Designs product packaging and labels on a correct dieline: box or carton template, panel layout, bleed, safe zones, barcode, and a print-ready PDF with separate cut and crease layers. Includes a tested reverse-tuck-end dieline generator. Use when the user asks for packaging design, a box template, a dieline, a product label, a bottle or jar label, a sticker, or an SVG die for a folding carton.
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Packaging and label dieline

You get a dieline in millimetres, artwork placed on the right panels, a barcode with its quiet zones, and a PDF the converter can plate. The standard: cut and crease on their own layers, 3 mm bleed (or the converter's value), nothing important in the safe zone edge, and a white-sample check before volume.

## Intake

| Question | Default |
|---|---|
| Product size in mm (L x W x D) and weight? | Ask; the box is built from the product |
| Style: tuck box, label, pouch, sleeve? | Reverse tuck end carton |
| Board and print method? | Folding carton, offset or digital; ask the printer |
| Barcode and mandatory text? | Barcode needed for retail; regulated text depends on the product and country |
| Finish (matte, foil, spot UV)? | None; extra layers if used |
| Quantity and printer known? | Ask for their template |

## Output levels

## Output levels

- **quick**: dieline SVG for the stated size.
- **standard** (default): dieline, panel layout, artwork brief and print-ready PDF.
- **detailed**: standard plus a 3D mockup and a barcode/compliance checklist.
- **expert**: detailed plus a printer-ready file with spot-colour layers, tolerances and a pre-production sample plan.
- **Audience:** `beginner` gets plain-language steps; `pro` gets specs and file settings; `client-ready` gets a presentation PDF plus the delivery folder.

## Workflow

1. **Get the printer's template** when one exists; it beats any generic one. Otherwise generate a starting dieline (inside dimensions, mm):
   `python3 scripts/tuck_box_dieline.py -L 60 -W 30 -D 120 --bleed 3 --out box.svg`
   Layers: `Dieline-Cut` (solid), `Dieline-Crease` (dashed), `Bleed-Guide`, `Labels`.
2. **Treat the output as a template, not a production die.** It ignores board thickness, lock slits and notches. Ask the converter to approve or supply theirs.
3. **Lay out panels:** front (brand, product name, hero), back (details, barcode), sides, top and bottom flaps. Keep text 3 mm or more inside folds and cuts; keep artwork 3 mm past the cut as bleed.
4. **Barcode:** EAN-13 at 80-200% magnification (100% is ideal); quiet zones 3.63 mm left and 2.31 mm right at 100%; print dark bars on a light flat background; digits visible below the symbol. The numbers come from the user's GS1 licence; never invent them.
5. **Regulated text** (ingredients, warnings, net quantity, origin) differs by product and market: list what you placed and tell the user to confirm against their local rules.
6. **Export:** PDF with the dieline on separate named layers, spot colours set to overprint, CMYK artwork, fonts outlined or embedded. Use `graphic-design-render-toolchain` for CMYK conversion and preflight.
7. **Prototype:** print at 100% on paper and fold it; always get a white sample before the run.

## Quality bar

- [ ] Dieline dimensions match the physical product plus the printer's allowances.
- [ ] Cut and crease are separate layers or spot colours, not mixed into artwork.
- [ ] 3 mm bleed, safe margin 3 mm or more inside trim and folds.
- [ ] Barcode quiet zones and magnification meet GS1 specs; it scans in a test.
- [ ] Panel orientation correct when folded (text upright on every face).
- [ ] Mandatory text list reviewed; legal check flagged to the user.
- [ ] Black text is a single-ink black, not four-colour build, for small type.

## Common mistakes

- **Using the generator output as the final die.** Board thickness shifts folds; get the converter's die.
- **Art stops at the cut line.** White slivers appear after trimming; extend bleed.
- **Upside-down panels.** Artists lay panels flat; fold a paper mockup to check.
- **Barcode too small or tinted.** It fails to scan; follow quiet zones and contrast.
- **Dieline in the artwork layer.** It prints; keep it on its own layer.

## Verify before done

1. Run the generator and open the SVG; show the flat size it reports.
2. Print or render a 100% proof and confirm fold orientation.
3. Test-scan the barcode image or note it was not scanned.

## Handover

- Dieline SVG/PDF, artwork PDF with layers, mockup images, barcode and compliance checklist, printer notes.

## Examples

1. "Design a box for a 60x30x120 mm bottle." Generates the dieline, lays out the panels, exports the PDF.
2. "Make a label for a 250 ml jar with a barcode." Label size from the jar, barcode placement and quiet zones.
3. "Fix my dieline; the printer says the file is wrong." Separates layers, adds bleed, checks fonts and colours.

## References

- `references/sources.md`: GS1 barcode sizing and quiet zones, print/dieline sources.
- `scripts/tuck_box_dieline.py`: tested; it generated a well-formed SVG for 60x30x120 mm. Template only.
