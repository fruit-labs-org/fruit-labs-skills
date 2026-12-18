---
name: 3d-product-model
description: Builds hard-surface 3D product models in Blender at real dimensions from a spec sheet or official photos, simple (blockout plus bevels) or detailed (support loops, subdivision, weighted normals, PBR materials). It suits phones, watches, earbuds, speakers, bottles and appliances for renders, films, web viewers and print. Use it when the user asks to model a product, "make a 3D model of this", recreate a device from photos or a datasheet, get a hero model for a render, or fix a model that looks toy-like or the wrong size.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# 3D product model (hard surface)

You get a clean, real-scale product model in a `.blend`. It has named parts, a bottom-centre origin, bevelled edges that catch light, and PBR materials that match the official colourways. It holds up in a 4K close-up and also exports cleanly to GLB or STL. It was used for hero models in paid product films: smartwatches with link bracelets, soundbars with subwoofers, earbuds.

## Intake

| Question | Default |
|---|---|
| Official dimensions (W x D x H mm) and source? | Take them from the official spec page; if missing, measure from orthographic photos against one known size |
| Detail level: `simple` (blockout + bevels) or `detailed` (support loops + subdivision, ports, seams, buttons)? | `detailed` for hero close-ups, `simple` for background or wide shots |
| Colourways and finishes? | From official images: name each finish (gloss, satin, brushed, anodised) |
| Where will it be used: film render, web/AR, 3D print? | Film render. For web/AR keep under 100k triangles; for print it must be watertight |
| Moving parts (lids, crowns, links, buttons)? | Separate objects, parented to a root empty, pivots at the real hinge |

## Output levels

- **quick**: a blockout at exact size with bevel modifiers and flat PBR. About 10 min. Good for storyboards.
- **standard** (default): `simple` hard surface with all visible features (buttons, ports, seams as insets), named parts and materials from `lib/mats.py`.
- **detailed**: support-loop topology or bevel + subdivision, weighted normals, micro-detail (brushing, knurling, speaker grille holes), all moving parts rigged with pivots.
- **expert**: detailed plus a texture-baked GLB variant, a print-ready variant, and a turntable proof at 4K.
- **Audience:** `beginner` gets the reason for each modelling choice; `pro` gets dimensions and face counts only; `client-ready` gets a turntable and a side-by-side against the official photo.

## Workflow

1. **Collect references.** Save the official images (front, side, back, detail) and the spec sheet into `reference/`. List every dimension with its source.
2. **Set units.** Metric, 1 BU = 1 m, length unit mm. Products are small, so a phone is 0.147 m tall. Never model at 1 BU = 1 cm. Lights, DOF and physics then behave wrongly.
3. **Block out from a spec JSON** (repeatable, scriptable):
   `blender -b --factory-startup --python scripts/product_from_spec.py -- spec.json /abs/model.blend --render /abs/proof.png --percent 25`
   See `examples/phone_spec.json` for the format: body shape, corner radius, edge bevel, and parts at mm positions with `rot_deg`. It prints `DIMS` per part, so you can check them against the spec.
4. **Refine the hard surface** (`references/modelling-methods.md`):
   - **Simple:** Bevel modifier (Angle limit 30°, 3 segments, harden normals) + Weighted Normal (keep sharp) + smooth shading.
   - **Detailed:** add support loops or a 2-segment bevel with profile 1.0 before Subdivision (render level 2), so the edges hold.
   - Cut seams, ports and buttons as real geometry, not textures, when they are seen closer than 30 cm.
5. **Materials.** Use Principled BSDF from the shared `lib/mats.py` (skill `3d-lighting-materials`). Vary roughness by part and add micro-texture (brushed: anisotropy or wave texture; plastic: fine noise in roughness).
6. **Naming and hierarchy:**
   - Collection `PRD_<model>`, root empty `PRD_<model>_root` at bottom centre.
   - Parts named `PRD_<model>_<Part>`.
   - Pivots at real hinges.
   - Apply scale (scale = 1,1,1) on every mesh.
7. **Proof.** Render a 3/4 hero, a straight front and a macro of one edge. Compare the front view with the official photo at the same focal length (85–100 mm), overlaid at 50 % opacity.
8. **Save** `models/<model>.blend` plus a numbered copy. Write the dimensions and part names into `AGENTS.md`.

## Quality bar

- [ ] Overall W/D/H within ±0.5 % (or ±0.2 mm) of the official spec; `DIMS` printed and compared.
- [ ] Scale applied on every object; the origin of the root is at bottom centre; the product stands on Z=0.
- [ ] Every hard edge has a bevel (0.2–1 mm on hand-held products) that shows a highlight line in a 4K render.
- [ ] No shading artefacts: no pinching or dark smears on flat faces (weighted normals, support loops).
- [ ] No n-gons on curved or subdivided areas; no overlapping duplicate faces (Merge by Distance clean).
- [ ] Materials are named `MAT_*`, roughness varies between parts, and colours match the official images under neutral light.
- [ ] Moving parts are separate, with pivots at the real hinge and rest transforms stored.
- [ ] Face budget fits the use: under 1–2 M for a film hero; under 100k triangles for web/AR.

## Common mistakes

- **Wrong scale** (model built in cm or "eyeballed"). DOF, light falloff and physics all go wrong. Fix: real metres, and check against the spec with `DIMS`.
- **Razor-sharp edges.** Real products never have them, and sharp edges render as CG. Fix: bevel everything, sized relative to the part.
- **Subdivision without support loops.** Boxes melt into soap bars. Fix: support loops or a bevel with profile 1.0 before Subsurf.
- **Smooth shading on a low-poly box** gives dark gradients across flat faces. Fix: Weighted Normal modifier plus harden normals on the bevel.
- **Library models of unknown scale** that carry their own floors and lights. Fix: model procedurally or import only the mesh, then rescale to the spec.
- **Fine details as textures** (ports, seams) break in close-ups. Fix: geometry for anything seen closer than about 30 cm.
- **Unapplied scale on parts.** Bevel widths then differ per part, and physics and exports break. Fix: apply scale, then add modifiers.

## Verify before done

1. Run the build script and show the `DIMS` lines next to the spec numbers.
2. Render the proof stills (3/4, front, edge macro) and look at them. Show the overlay against the official photo.
3. Check the mesh: select non-manifold geometry (for print and web); run Merge by Distance and confirm 0 vertices removed on a clean model.
4. Confirm that applied scale is 1,1,1 on every object (print the transforms in a headless run).

## Handover

- `models/<model>.blend` (plus numbered copies), `spec.json`, a dimension table with sources.
- Proof stills: 3/4, front, edge macro, and the overlay against the official photo.
- Part list with pivots and moving ranges for the animators.

## Examples

1. "Model this phone from the spec page: 147.6 x 71.5 x 8.3 mm, titanium frame, matte glass back." Gives a detailed model with bevelled frame, camera plateau, buttons, two finishes and the dimension check.
2. "Quick blockout of the soundbar and subwoofer for the storyboard." Gives simple boxes at exact size with grille insets and bevels, about 10 min.
3. "The watch looks like a toy, fix it." Adds bevels, weighted normals and roughness variation, checks the scale, and renders a before/after macro.
4. "Make the earbud case lid open on a real hinge." Separates the lid, puts the pivot on the hinge axis, stores the rest transform and limits the rotation to 0–105°.

## References

- `references/modelling-methods.md`: simple vs detailed methods, bevel sizes, topology rules, decision guide.
- `references/sources.md`: Blender manual and API sources.
- `scripts/product_from_spec.py`: spec-to-model builder (tested headless on Blender 5.3).
- `examples/phone_spec.json`: example spec.
