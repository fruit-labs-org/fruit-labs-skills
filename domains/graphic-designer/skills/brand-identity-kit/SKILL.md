---
name: brand-identity-kit
description: Builds a complete brand identity kit: logo system, colour palette with accessible contrast, type pairing, usage rules, and a brand guidelines document with ready-to-use asset files. Use when the user asks for a brand identity, brand guidelines, brand book, style guide, visual identity system, 'branding for my business' or a full kit beyond a single logo.
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Brand identity kit

You get a coherent system, not a loose logo: logo variants, colour and type rules, usage do/don't, and a guidelines PDF with the asset folder. The standard: every colour pair passes WCAG 2.2 AA contrast, files cover print and screen, and a stranger could apply the brand correctly from the document alone.

## Intake

| Question | Default |
|---|---|
| What does the business do, for whom? | Ask; this drives everything |
| Three personality words? | Trustworthy, modern, warm |
| Existing logo or assets to keep? | Start fresh; use `logo-design` for the mark |
| Where will it appear first? | Web, social, one print piece |
| Competitors or brands you like and dislike? | Ask for two of each |
| Languages and scripts? | English |

## Output levels

## Output levels

- **quick**: palette, two typefaces and a one-page summary.
- **standard** (default): logo system, palette, type, usage rules, guidelines PDF (8-12 pages) and asset folder.
- **detailed**: standard plus templates (social, letterhead, card), icon style and imagery direction.
- **expert**: detailed plus tone of voice, motion and accessibility rules, and a design-token file for developers.
- **Audience:** `beginner` gets plain-language steps; `pro` gets specs and file settings; `client-ready` gets a presentation PDF plus the delivery folder.

## Workflow

1. **Strategy page:** audience, positioning, three personality words, a one-line promise.
2. **Logo system:** primary, horizontal, stacked, icon-only, one-colour, reversed. Use `logo-design` for the mark and `scripts/logo_pack.py` there for exports.
3. **Colour:** one primary, one secondary, one accent, neutrals, plus success/warning/error if digital. Record HEX, RGB, CMYK (via the print profile of the printer) and a Pantone only if the printer needs it. Test every text/background pair for contrast: 4.5:1 for normal text, 3:1 for large text and UI (WCAG 2.2 AA).
4. **Type:** a heading and a body family with licences that allow web and print use (open-licence families are the safe default); define sizes, line height and weights.
5. **Rules:** clear space (e.g. height of a letter of the logo), minimum size for print and screen, do/don't examples, background rules.
6. **Imagery and icons:** a style paragraph and three example directions; icon stroke and corner rules.
7. **Assemble the guidelines** as a PDF (see `graphic-design-render-toolchain` to render HTML to PDF), and export the asset folder.
8. **Tokens (expert):** write colours and type scale as a JSON or CSS variables file.

## Quality bar

- [ ] All text/background pairs listed in the guide meet WCAG 2.2 AA contrast (ratios shown).
- [ ] Logo has one-colour and reversed versions, and a documented minimum size.
- [ ] Colour values given for screen (HEX/RGB) and print (CMYK), with a note that CMYK needs a printer proof.
- [ ] Fonts are licensed for the intended use; licence noted.
- [ ] Guidelines include at least 3 do/don't examples.
- [ ] Files named consistently and delivered in SVG, PNG and PDF.
- [ ] Brand holds at 16 px favicon and on a one-colour stamp.

## Common mistakes

- **Pretty palette that fails contrast.** Brand-colour text on tints is unreadable; test pairs first.
- **Too many fonts.** Two families are enough; more makes the brand look unplanned.
- **CMYK values converted by formula.** They shift in print; get a proof.
- **Logo only works large.** Test at favicon and embroidery sizes.
- **Guidelines nobody can follow.** Show examples, not adjectives.

## Verify before done

1. Show a contrast table (foreground, background, ratio, pass/fail).
2. Render the guidelines PDF and look at every page.
3. Open the asset folder listing and confirm each variant exists.

## Handover

- Guidelines PDF, logo files (SVG/PNG/PDF, colour/mono/reversed), palette and type sheet, templates, token file, licence notes.

## Examples

1. "Create a brand identity for my bakery." Strategy, palette, type, logo variants, guidelines PDF.
2. "We have a logo; build brand guidelines around it." Extracts colours, defines clear space and type, writes the guide.
3. "Check our colours for accessibility and fix them." Contrast table and adjusted palette.

## References

- `references/sources.md`: WCAG 2.2 contrast, colour profile and font licence sources. No scripts; reuse `logo-design/scripts/logo_pack.py`.
