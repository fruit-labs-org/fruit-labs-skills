# Design apps: when to leave code

Code (SVG, HTML/CSS) is the fastest way for an agent to produce, version and batch designs. Switch to an app when the client edits the file, or when print needs features code can't give.

| Need | Use | Why |
|---|---|---|
| Client will edit later, UI or social templates | Figma (or Penpot, open source) | shared files, components, variables; export PNG/SVG/PDF |
| Print PDF/X-4, CMYK, spot colours, overprint | InDesign, Affinity, Scribus | output intents, separations preview, preflight |
| Logo or illustration master with Pantone swatches | Illustrator, Affinity, Inkscape (RGB only) | vector precision, swatch libraries |
| Photo retouch (frequency separation, dodge/burn, cloning) | Photoshop, Affinity, GIMP | brush-level control |
| Quick social or marketing assets by non-designers | Canva | brand kits, templates the client can reuse |
| Packaging dielines | Illustrator or Affinity plus the converter's die, Esko-style tools at the converter | spot layers for cut and crease, 3D mock-ups |

Notes (2026):
- **Affinity** is now one app (vector, photo and layout) and free for individuals, made by Canva. It imports PSD, AI and IDML. Check the export dialog for the PDF/X presets you need.
- **GIMP 3.2** is current. It has colour management. Check CMYK export support in its docs before promising a CMYK TIFF.
- **Scribus** is the open-source DTP app with CMYK, spot colours and PDF/X export. Use it when no paid app is available.
- **Penpot** is open-source and SVG-native; good when the client wants self-hosted design files.

## How an agent works with apps
1. **Through MCP or plugins** when the user has a connector (Figma, Canva, Adobe and others). Read the file, create frames or variants, export. Never publish or share from the user's account without asking.
2. **By file hand-off:** generate SVG (opens in every vector app), PDF (opens in Illustrator, Affinity, Inkscape) or IDML/ICML only if you have a verified generator. Give the designer a short "how to finish" note: profile, spot names, layers.
3. **By scripting:** Illustrator and InDesign support ExtendScript/UXP, Photoshop UXP, and GIMP Python-Fu, and Scribus has a Python scripter. Use these for batch jobs on the user's machine, with the user's approval.
4. **Computer use** (clicking through the GUI) is the last resort. It's slow and fragile; use it only for one-off steps like a PDF/X export preset.

## Hand-off checklist to a designer or printer
- [ ] Fonts included or outlined, with licence noted.
- [ ] Linked images included at full resolution (not screenshots).
- [ ] Layers named: `Art`, `Text`, `Dieline-Cut`, `Dieline-Crease`, `Spot-UV`, `Foil`, `Guides`.
- [ ] Colour list: HEX, RGB, CMYK (with profile) and Pantone for each brand colour.
- [ ] Trim, bleed and safe sizes written down, plus page count and folding order.
