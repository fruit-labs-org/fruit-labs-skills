---
name: product-photo-editing
description: Edits product photos for stores and marketplaces: cut-out, pure-white background, consistent sizing and centring, colour and shadow clean-up, batch export in sRGB. Includes a tested white-background padding script. Use when the user asks to remove a background from product photos, make white-background images for Amazon or a shop, retouch product shots, batch-resize catalogue images or 'make these look professional'.
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Product photo editing

You get consistent, marketplace-compliant product images: clean cut-outs, a pure white or branded background, equal framing across the set, and accurate colour. The standard: the main image meets the marketplace's rules, the product is represented truthfully, and the whole set looks like one shoot.

## Intake

| Question | Default |
|---|---|
| Where will the images be used (marketplace, own shop, ads)? | Marketplace main images plus shop secondary images |
| Background: pure white, light grey, scene? | Pure white main, lifestyle secondary |
| Canvas size and format? | 2000 x 2000 px, sRGB JPEG quality 90-92 |
| Number of products and variants? | Batch; ask for the folder |
| Retouch level (dust only, or heavy)? | Light: dust, wrinkles, reflections; never change the product |
| Colour accuracy reference? | Ask for a reference colour or the physical product |

## Output levels

## Output levels

- **quick**: one sample image edited for approval.
- **standard** (default): full batch cut-out, white background, consistent framing, export.
- **detailed**: standard plus shadows, colour matching, secondary-image templates and a naming scheme.
- **expert**: detailed plus a retouch log, before/after sheet and marketplace compliance checks per channel.
- **Audience:** `beginner` gets plain-language steps; `pro` gets specs and file settings; `client-ready` gets a presentation PDF plus the delivery folder.

## Workflow

1. **Triage originals:** sharp, uncropped, product complete, consistent lighting. Reshoot advice for bad ones (see Common mistakes).
2. **Cut out** to a transparent PNG with the user's tool of choice (a design app's subject selection, or an open-source background remover run where the user permits software installs). Clean edges at 200% zoom; keep the real contact shape.
3. **Place on white and size consistently:**
   `python3 scripts/white_bg_pad.py cutouts/*.png --outdir main/ --size 2000 --fill 0.85`
   Add `--shadow` for secondary images only. The script never upscales (`--max-upscale 1.0`), skips existing outputs unless `--force`, and warns when the cut-out is too small for the requested fill.
4. **Colour:** white balance on a neutral, match to the physical product, keep sRGB. Do not oversaturate; returns cost more than a dull photo.
5. **Retouch:** remove dust and stray reflections; never remove real defects, labels or features that the buyer will get.
6. **Marketplace check:** read the channel's current image rules before delivery. Amazon's main image: pure white background (RGB 255,255,255), product fills about 85% of the frame, at least 1000 px on the longest side for zoom, no text, graphics or props; verify against the category page.
7. **Name and export:** `<sku>_main.jpg`, `<sku>_02.jpg`, and so on.

## Quality bar

- [ ] Background pixel check: corners are exactly 255,255,255 on white images.
- [ ] Product fills 85% (or the channel's figure) of the longest side, centred.
- [ ] Longest side at least 1000 px (2000 px delivered); no upscaling blur.
- [ ] Edges clean at 100% with no halo or fringe.
- [ ] Colour matches the product; sRGB embedded.
- [ ] No added text, badges or watermark on main images.
- [ ] Set looks consistent: same framing, same shadow style.
- [ ] No change to the real product (no removed damage or features).

## Common mistakes

- **Fake white that is 250.** Marketplaces flag it; check the pixels, not the eye.
- **Cutting out sharp-edged, glossy or glass products with one click.** Edges and reflections need manual cleanup.
- **Upscaling small cut-outs.** They look soft; reshoot or flag it.
- **Heavy shadow on the main image.** Many channels forbid it; keep shadows on secondary images.
- **Inconsistent framing.** Products look different sizes in a grid; fix the fill ratio across the set.
- **Over-retouching.** Misrepresenting the product causes returns and policy strikes.

## Verify before done

1. Run the script and show its `OK` lines; open one output and print the corner pixel (255,255,255).
2. Build a contact sheet of the set and look at it for consistency.
3. Check each image's size and colour profile with an image tool.

## Handover

- Final images (main and secondary), a contact sheet, the cut-out PNGs, naming list and channel-rule notes.

## Examples

1. "Make these 40 product photos Amazon-ready." Cut-out, 2000 px white background, 85% fill, checks, batch export.
2. "Remove the background and keep a soft shadow for my shop." Cut-out with `--shadow`, secondary-image set.
3. "The photos look dull and inconsistent." Colour correction and framing standardisation, with before/after.

## References

- `references/sources.md`: marketplace image rules, colour management.
- `scripts/white_bg_pad.py`: tested on a generated cut-out (1000 px canvas, corner pixel 255,255,255, upscale warning shown).
