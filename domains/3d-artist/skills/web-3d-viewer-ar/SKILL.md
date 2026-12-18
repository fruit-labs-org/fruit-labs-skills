---
name: web-3d-viewer-ar
description: Puts a 3D product on a web page with an interactive viewer and a View in your space AR button. Exports a web-ready GLB (and USDZ for iPhone) from Blender, audits triangle, material and texture budgets, optimises with glTF-Transform and ships a model-viewer page. Use when the user asks for a 3D viewer on a website, AR try-in-your-room, GLB or USDZ export, a model-viewer embed, or 'view in AR' for products.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Web 3D viewer with AR

You get a GLB (plus USDZ), an optimised file under budget, and a drop-in HTML viewer that opens AR on Android (WebXR, Scene Viewer) and iPhone (Quick Look). The standard: loads fast on mobile, true-to-scale, with a poster image and accessible controls.

## Intake

| Question | Default |
|---|---|
| Source model (.blend, GLB, CAD export)? | Ask for the file; no file means build with `3d-product-model` first |
| Real-world size in metres? | Read from the model; confirm |
| Target page weight? | GLB at 10 MB or less, ideally 3 MB |
| iPhone AR needed? | Yes (provide USDZ) |
| Embed in what (static HTML, CMS, React)? | Static HTML with the template |

## Output levels

## Output levels

- **quick**: export GLB and the budget audit.
- **standard** (default): GLB, USDZ, optimised file, viewer page, poster.
- **detailed**: standard plus lighting/environment tuning, variants (colour swaps) and an analytics hook.
- **expert**: detailed plus a test matrix on real devices and a fallback for non-AR browsers.
- **Audience:** `beginner` gets plain-language steps; `pro` gets settings and numbers; `client-ready` gets a short summary with preview images and the delivery files.

## Workflow

1. Prepare in Blender: real scale in metres, origin at the base centre, applied transforms, PBR materials only (Principled BSDF with image textures). Bake procedural nodes to textures.
2. Export and audit:
   `blender -b product.blend --python scripts/export_glb.py -- --out /path/out/product.glb --usdz /path/out/product.usdz --max-tex 2048`
   Read the `AUDIT` and `BUDGET` lines (triangles, materials, size).
3. Optimise with glTF-Transform (check the installed version; the default compression of `optimize` has changed between releases, so run steps separately and re-check the result):
   `npx @gltf-transform/cli optimize product.glb product.min.glb --compress meshopt --texture-compress webp`
   Use `draco` instead of meshopt only if the viewer is configured for it. Keep the original GLB.
4. Make `poster.webp` (render at the viewer's first-view angle, under 100 KB).
5. Copy `scripts/viewer.html`, set `src`, `ios-src`, `poster`, `alt`, and pin the model-viewer version.
6. Serve over HTTPS (AR needs it). Local preview: `python3 -m http.server 8000`.
7. Test on a real Android and iPhone: tap AR, check scale against a known object.

## Quality bar

- [ ] GLB at or under 10 MB (aim 3 MB); triangles at or under 100k; at most 10 materials; textures at most 2048 px (Scene Viewer guidance).
- [ ] Model is true to scale (a 30 cm object measures 30 cm in AR).
- [ ] `alt` text and `camera-controls` set; the AR button is at least 44 px tall and keyboard-focusable.
- [ ] Poster shows before load; page works without AR (plain 3D view).
- [ ] USDZ opens in Quick Look on a real iPhone.
- [ ] Largest Contentful Paint not blocked by the model (`loading="lazy"` or poster).

## Common mistakes

- **Procedural materials.** glTF drops them; the model shows grey. Bake first.
- **4K textures "for quality".** Mobile memory limits make AR fail to launch. Cap at 2048 and compress.
- **Wrong scale.** Exporting in centimetres units gives a toy-size chair. Check metres and +Y up.
- **HTTP hosting.** WebXR and Scene Viewer require HTTPS.
- **Auto-generated USDZ trusted blindly.** Provide your own USDZ and test it on a device.
- **Unpinned CDN version.** A major release can change attributes; pin it.

## Verify before done

1. Show the `GLB ... BUDGET` output lines and final file sizes.
2. Open the page in a browser; screenshot the viewer with the poster loaded.
3. State which devices you could not test (AR needs a phone).

## Handover

- `product.glb`, `product.usdz`, `poster.webp`, `index.html`, a short embed note, and the budget report.

## Examples

1. "Add a 3D viewer with AR to my product page." Exports, optimises, delivers the viewer page.
2. "Export this chair as USDZ so it works on iPhone." Runs the exporter, reports size and Quick Look test steps.
3. "My GLB is 40 MB, make it web-ready." Audits, resizes textures, compresses, reports before/after.

## References

- `references/sources.md`: model-viewer, Scene Viewer, Quick Look, glTF-Transform docs.
- `scripts/export_glb.py`: tested headless in Blender (GLB and USDZ written, audit lines printed). `scripts/viewer.html`: template, not run on a device in this session.
