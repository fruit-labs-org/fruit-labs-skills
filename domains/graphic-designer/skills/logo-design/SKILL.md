---
name: logo-design
description: Designs a professional logo the way a studio sells it. You get a short discovery, 3 distinct concepts, 2 rounds of revisions, and a final file pack in every format (SVG, PDF, EPS, PNG, favicon and app icons) in colour, black, white and icon-only versions, with a mini usage guide. It is built as vector SVG by code, or in Illustrator, Affinity, Figma or Inkscape. Use it when the user says "make me a logo", "design a logo for my business", "logo concepts", "refresh our logo", "brand mark", "wordmark", "monogram", "favicon from my logo" or "send me the logo files".
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Logo design (3 concepts, 2 revisions, all formats)

A logo that works at 16 px and on a 3 m sign, in one colour, on light and dark backgrounds. The process is fixed: brief → 3 genuinely different concepts → the client picks one → up to 2 revision rounds → final pack. Every concept is shown in context (on a card, a phone screen, a sign) with the real brand name in real fonts, never on a blank artboard alone.

## Intake

1. **Name exactly as it must appear, and any tagline?** Default: the name only; the tagline is a separate lock-up.
2. **What does the business do, for whom, and the 3 adjectives it should feel like?** Default: infer from the website or description and confirm the 3 words.
3. **Logo type preference?** Wordmark, lettermark/monogram, symbol + wordmark, emblem, or mascot. Default: symbol + wordmark (gives an icon for favicons and apps).
4. **Colours to use or avoid, and competitors to stay away from?** Default: 1 primary + 1 neutral, and check the 3 nearest competitors.
5. **Where will it live most?** App icon, signage, embroidery, packaging, social avatar? Default: digital first, plus a one-colour print version.
6. **Existing assets to keep?** Old logo equity, fonts. Default: none.

## Output levels

- **quick:** 3 black-and-white concepts (SVG + PNG) with a one-line rationale each.
- **standard (default):** 3 concepts in colour, each on a presentation board with mock-ups, then 2 revision rounds, then the final pack.
- **detailed:** adds a construction grid, clear-space and minimum-size rules, a colour spec (HEX/RGB/CMYK/Pantone) and a 2-page usage guide.
- **expert:** adds a trademark-conflict pre-screen checklist, a motion version (logo reveal), and a full brand kit (see `brand-identity-kit`).
- **Audience:** `beginner` explains logo types and why vector matters; `pro` uses studio terms; `client-ready` gives boards and named files only.

## Workflow

1. **Discovery (15 min):** write `brief.md` with name, audience, 3 adjectives, competitors (collect their logos for a mood board), where it lives, must-avoid. Confirm it with the user.
2. **Explore wide before narrowing:** sketch 15–30 thumbnail ideas in words (metaphor, letterform, shape, negative space). Pick 3 that differ in **idea**, not in colour:
   - A: a typographic wordmark (custom letter tweak, ligature or cut).
   - B: symbol + wordmark (a simple geometric mark from the name or the service).
   - C: a bolder or unexpected route (monogram, negative space, emblem).
3. **Build each concept as SVG** on a grid (e.g. a 24-unit grid; circles and curves from a consistent radius set). Start in **black only**: if it doesn't work in black, colour won't save it. Then pick colour from the 3 adjectives and check contrast on white and on the dark brand colour.
   - Wordmarks: start from a licensed font (OFL is the safest licence for logos) and **outline and customise** it (spacing, one distinctive letter). Never ship a font-only logo without checking the licence allows logo use.
4. **Test each concept** before showing it: 16 px and 32 px (favicon), 1-colour, reversed (white on dark), 10 mm wide in print, squint/blur test, mirror check for accidental shapes, and a quick similarity search against known marks.
5. **Present** with one board per concept (HTML rendered by `../graphic-design-render-toolchain/scripts/render_html.sh`):
   - logo large on white and on the brand dark
   - favicon size
   - business card, app icon and storefront/sign mock-ups
   - 2-line rationale
   Use the real name and real fonts. Show locally and get feedback before anything is shared further.
6. **Revisions:** round 1 = changes to the chosen concept (or a merge of 2). Round 2 = refinements (kerning, weight, colour). Log each request and change in `revisions.md`. Extra rounds or a new direction are a new scope; say so.
7. **Finalise the master:**
   - all text outlined, no strokes that should be fills, no stray points (simplify paths), whole-unit coordinates where possible
   - `viewBox` tight to the artwork plus a clear-space version
   - variants: primary horizontal, stacked, icon-only, black, white (reversed)
8. **Export the pack:** `python3 scripts/logo_pack.py --name <brand> --out dist/<brand>-logo --svg primary=primary.svg --svg stacked=stacked.svg --svg black=black.svg --svg white=white.svg --icon icon.svg --icon-bg "#<brand-dark>"`. For EPS and text-to-path PDFs use `../graphic-design-render-toolchain/scripts/svg_export.sh`. CMYK/Pantone print files are finished in a vector app (see `references/deliverables.md`).
9. **Mini guide:** a 1–2 page PDF with clear space (e.g. the height of one letter), minimum size (e.g. 20 mm print / 24 px screen for the full logo), colours, and don'ts (stretch, recolour, shadow, busy photo backgrounds).

## Quality bar

- [ ] 3 concepts differ in idea (type, symbol or approach), not just in colour or font.
- [ ] Each concept works in solid black and in solid white on dark, with no gradients needed.
- [ ] Legible at 16 px (icon) and 20 mm wide (full logo in print).
- [ ] Masters are clean vector: text outlined, no embedded bitmaps, no filters, `viewBox` set.
- [ ] Brand colour on white meets ≥ 3:1 contrast (WCAG 2.2 non-text contrast) for UI use. Logos are exempt from the text rule, but low contrast still fails on screens.
- [ ] Font licence allows logo use and is recorded.
- [ ] Final pack: SVG, PDF, EPS, PNG (transparent, 3 sizes), favicon.ico/svg, apple-touch 180, 192/512 icons; colour, black, white, icon-only.
- [ ] Colour spec has HEX, RGB, CMYK (with the profile named) and an optional Pantone match.
- [ ] Revision log shows what changed per round.

## Common mistakes

- **Three concepts that are one idea in three colours.** The client then picks by colour, not by idea. Fix: build the concepts in black first and diverge on the metaphor.
- **Thin details and tiny counters** vanish at favicon size. Fix: make a separate simplified icon, and test at 16 px before presenting.
- **Trendy gradients and 3D** fail on embroidery, fax, single-colour print and dark mode. Fix: flat master, effects only in optional "expressive" versions.
- **An unedited font as the logo.** It isn't ownable, and the licence may forbid it. Fix: customise and outline it, and record the licence.
- **Delivering only a PNG.** The client comes back for "the vector". Fix: send the full pack on day one.
- **Endless revisions.** Fix: state "3 concepts, 2 revision rounds" up front and log each round.
- **Accidental resemblance** to a famous mark or a rude shape. Fix: mirror, rotate and blur tests, and a similarity search. Recommend a trademark search by a professional before registration.

## Verify before done

- Render a contact sheet: every variant on white, on the brand dark and on a mid-grey photo, at 16, 32, 64 and 512 px. Look at it.
- `grep -c "<text" *.svg` must print 0 for the delivery SVGs. `pdfimages -list` on the PDFs must list no images (pure vector).
- `python3 ../graphic-design-render-toolchain/scripts/preflight_image.py dist/<brand>-logo/png/*.png` (transparent PNG, sRGB).
- Check the result against `brief.md`: name spelled right, adjectives, must-avoid list.

## Handover

`dist/<brand>-logo/` containing svg/, pdf/, eps/ (if made), png/, favicon/, README.txt, plus `<brand>-logo-guide.pdf`, `brief.md`, `revisions.md`, the source files, and the font name and licence.

## Examples

- "Make me a logo for my bakery called Crumb & Co, warm and modern." → Brief, 3 boards (wordmark, wheat-ampersand symbol, round emblem) with mock-ups, then revisions and the pack.
- "I picked concept B, make the icon bolder and try navy." → Round-1 revision board with 2 variants and an updated `revisions.md`.
- "Send me all the logo files for my printer and website." → The full pack with README.txt and the print colour spec.
- "Turn our logo into a favicon and app icon." → favicon.ico/svg, apple-touch-icon.png, icon-192/512 and HTML link tags.

## References

- `references/process.md`: discovery questions, concept-generation techniques, the presentation board layout and the revision protocol. Read it at steps 1–6.
- `references/deliverables.md`: the file-format matrix (who needs which file), colour spec, clear space and minimum size, and CMYK/Pantone finishing. Read it at steps 7–9.
- `references/sources.md`
