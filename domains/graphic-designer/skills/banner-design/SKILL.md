---
name: banner-design
description: Designs banners for screen and print. On screen that means display ads in the standard sizes (300×250, 728×90, 160×600, 300×600, 320×50, 970×250) under the 150 KB limit, website hero banners and social cover images. In print it means roll-up/pull-up stands, vinyl/PVC banners, mesh and backdrops, at the correct scale, ppi, bleed, hems and eyelets. Use it when the user asks for a "banner", "web banner", "display ads", "ad set in all sizes", "hero banner", "roll-up banner", "standee", "flex banner", "vinyl banner", "backdrop", "cover image" or "LinkedIn/YouTube banner".
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Banners: display ads, web heroes, roll-ups and vinyl

One message, readable in 1–3 seconds, at every size in the set. Web banners are pixel-exact and within file-size limits, with one template adapted per size, never just scaled. Print banners are built at a known scale with the right ppi, bleed, hem and eyelet zones, and a PDF the large-format printer accepts.

## Intake

1. **Screen or print, and the exact placements or sizes?** Default (screen): the Google core set 300×250, 728×90, 300×600, 160×600, 320×50, 970×250. Default (print): roll-up 850×2000 mm visible.
2. **Single message and CTA?** Default: headline ≤ 5 words, CTA 2–3 words, logo.
3. **Ad network rules?** Default: Google Ads uploaded images: GIF/JPG/PNG ≤ 150 KB; animated GIF ≤ 30 s and slower than 5 fps.
4. **Print: the printer's template** (roll-up visible area, base hidden zone, hem/eyelet specs)? Default: ask; otherwise 850×2000 mm roll-up with ~100 mm hidden at the bottom.
5. **Viewing distance (print)?** Default: 2–5 m, so 1:1 at 100–150 ppi or 1:4 scale at 400–600 ppi.
6. **Brand kit and imagery?** Default: ask; fonts as files.

## Output levels

- **quick:** one size, one PNG (or one print PDF).
- **standard (default):** the full size set from one template, a contact sheet and a file-size report (screen); or a print PDF with a preview and spec note (print).
- **detailed:** adds an HTML5 or animated GIF version, 2 headline variants, a hero banner with responsive crops (desktop/tablet/mobile).
- **expert:** adds a CMYK/PDF-X version for print, stand mock-ups, an A/B plan and a tracking-URL checklist.
- **Audience:** `beginner` explains why each size is designed separately; `pro` gives specs; `client-ready` gives files and a spec sheet.

## Workflow

### Screen banners
1. **Copy first:** headline, optional support line, CTA, legal line if needed.
2. **One HTML template with CSS per size class** (`references/banner-specs.md`): wide (728×90, 970×90/250), box (300×250, 336×280), tall (160×600, 300×600), mobile (320×50, 320×100).
   - Leaderboards and mobile strips: logo, headline, CTA in one row. Drop the support line.
   - Skyscrapers: stacked layout, visual on top, CTA at the bottom.
3. **Render each size** at 1×: `render_html.sh banner.html out/300x250.png 300 250 1` (one HTML with a `?size=` hash, or one file per size).
4. **Fit the file size:** PNG for flat colour, JPEG 70–85 for photos. Check ≤ 150 KB with `ls -l`. Reduce colours (PNG-8) before cutting quality.
5. **Animated:** max 30 s and slower than 5 fps (Google). Keep the end frame complete (logo + CTA), loop max 3 times.
6. **Border:** add a 1 px grey border when the background is white or near-white, so the ad doesn't bleed into the page.

### Website hero banner
- Design at 1920×800 (or the site's container), then make art-directed crops: tablet 1024×600 and mobile 750×1000. Keep the subject inside the centre 60 %.
- Text in HTML over the image (not baked in), for SEO, accessibility and translation. Export the image as AVIF/WebP plus a JPEG fallback, under ~200 KB for the mobile crop.

### Print banners
1. **Get the template.** Typical roll-up: 850 × 2000 mm visible, plus a hidden zone at the bottom (often 80–150 mm, printer-specific) and a top rail clamp of ~10–20 mm. Nothing important in either.
2. **Build at scale:** 1:1 at 100–150 ppi, or a 1:4 or 1:10 document with the ppi raised by the same factor (1:4 at 400–600 ppi = 100–150 ppi at full size). Write the scale in the file name.
3. **Hierarchy for distance:** logo and headline in the top third (eye level is ~1.5 m), headline cap height ≥ 25 mm per metre of viewing distance (rule of thumb), CTA/URL at mid-height, nothing key below ~700 mm.
4. **Vinyl/PVC:** add the hem (often 20–40 mm folded) and eyelet zone (every 300–500 mm, 25–30 mm from the edge). Keep text ≥ 50 mm from the edges. Mesh for windy outdoor sites.
5. **Export:** PDF at scale with bleed per printer (often 5–10 mm for large format), CMYK if requested, images checked at effective ppi.

## Quality bar

- [ ] Each screen size is its own layout; nothing is a squashed copy.
- [ ] Exact pixel size and ≤ 150 KB (or the network's limit); GIF animation ≤ 30 s and < 5 fps.
- [ ] Headline readable at 1× on the smallest size (≥ 14 px on 320×50; ≥ 18 px on 300×250).
- [ ] CTA looks clickable (button shape, contrast ≥ 4.5:1 for its text).
- [ ] The end frame of an animation carries logo, message and CTA.
- [ ] Print: effective ppi ≥ 100 at full size, bleed and hidden zones per the printer's template, nothing key in hem, eyelet or base zones.
- [ ] Claims, prices and dates checked; landing URL works and carries the campaign's UTM tags.

## Common mistakes

- **Scaling one design to every size.** A 728×90 becomes unreadable. Fix: per-size layouts from one template.
- **Too much text.** Banners are glanced at. Fix: 5-word headline, cut everything else.
- **Large-format at 300 ppi full size** gives multi-GB files the RIP chokes on. Fix: 100–150 ppi at 1:1, or build at scale.
- **Text in the roll-up base or top clamp** gets hidden by the stand. Fix: the printer's template overlay.
- **Thin fonts on vinyl at distance** disappear. Fix: regular or medium weights; the thin-title house style is for close-up screens.
- **Ignoring file-size limits** gets the ad rejected at upload. Fix: check the size in the verify step.

## Verify before done

```bash
for f in out/*.png; do python3 ../graphic-design-render-toolchain/scripts/preflight_image.py "$f"; ls -l "$f"; done
```
- Contact sheet of all sizes at 1×. Read each one at 1× (not zoomed).
- Print: `preflight_image.py banner.pdf --size-mm <w+2b>x<h+2b>` at the document scale, and check image ppi with `pdfimages -list`.

## Handover

Screen: `out/<campaign>-<w>x<h>.(png|jpg|gif)`, contact sheet, size and weight report, source template, UTM link list. Print: `<campaign>-rollup-850x2000-1to1.pdf`, a preview PNG, and the printer note (size, scale, bleed, material, finishing: hem, eyelets, pole pockets).

## Examples

- "Make Google display ads in all main sizes for our summer sale." → 6–9 sizes from one template, each ≤ 150 KB, a contact sheet.
- "Design a roll-up banner for our booth, 85×200 cm." → A scaled print PDF with hidden zones respected, a preview and a spec note.
- "Hero banner for our homepage that works on mobile." → Desktop, tablet and mobile art-directed crops plus HTML text overlay guidance.
- "Shop-front flex banner 10×3 ft." → A 1:4-scale PDF at 400 ppi, hem and eyelet zones, large bold type for 10 m reading.

## References

- `references/banner-specs.md`: size table, layout per size class, file-size tactics, roll-up and vinyl specs and type size by distance. Read it at steps 2 and the print section.
- `../graphic-design-render-toolchain/references/print-specs.md`
- `references/sources.md`
