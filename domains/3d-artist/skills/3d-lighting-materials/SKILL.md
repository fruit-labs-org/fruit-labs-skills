---
name: 3d-lighting-materials
description: Lights and shades 3D products in Blender for a premium studio look. Covers dark studio sets, area key with coloured rims, emissive softbox strips for reflections, AgX colour management, Principled BSDF recipes (brushed steel, gold, glass, ceramic, rubber, wood, screens), EEVEE glass that needs raytrace refraction, Cycles for jewellery, and a look audit. Use it when the user says a render looks flat, plastic, CG, dark or "like Roblox", when glass or chrome renders black, or when they ask for product lighting, studio lighting, materials, shaders, a look-dev pass or EEVEE vs Cycles.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# 3D lighting and materials (product studio)

You get a product that looks photographed in a high-end studio. Soft key light, crisp rims and long softbox reflections run along the chamfers. Materials read as real metal, glass and plastic, colour runs through AgX, and the whole look is repeatable from one script. The look was proven on paid films of watches, soundbars, earbuds and jewellery. Most fixes were for "too CG" feedback: black glass, flat light and uniform roughness.

## Intake

| Question | Default |
|---|---|
| Mood: dark premium, bright white, or coloured environment? | Dark premium studio (world 0.004, glossy dark floor) |
| Hero materials? | From the product page: list each finish (gloss, satin, brushed, anodised, glass) |
| Engine? | EEVEE for films (3–10× faster); Cycles for jewellery, gems and caustic-heavy close-ups |
| Brand accent colour in light? | One accent at most, on a rim or a strip; the product's own colours stay neutral |
| Delivery: 4K film or stills? | 4K film: 32 EEVEE samples, raytracing on |

## Output levels

- **quick**: run the audit, fix glass and the view transform, add the studio rig, and render one still.
- **standard** (default): the studio rig tuned to the product, a full materials pass from `lib/mats.py`, and 3 proof stills.
- **detailed**: standard plus micro-texture (brushing, anisotropy, fingerprint-free coat), light linking or light groups, per-shot light tweaks, and a 4K s/frame benchmark on both machines.
- **expert**: detailed plus a Cycles variant for hero close-ups, a lighting diagram, and a look-book page (material table with swatches).
- **Audience:** `beginner` explains why each light exists; `pro` gets values; `client-ready` gets a before/after still pair.

## Workflow

1. **Audit what exists:** `blender -b scene.blend --python scripts/studio_rig.py -- --audit-only`. It flags glass without raytrace refraction, mirror-like metals (roughness under 0.03), uniform roughness, raytracing off, and a non-AgX view.
2. **Add the studio rig**, sized to the subject:
   `blender -b scene.blend --python scripts/studio_rig.py -- --subject PRD_x_root --save out.blend --render proof.png --percent 25`
   It adds:
   - an inward-facing cylinder backdrop and a dark floor (base 0.012, roughness 0.22, coat 0.6)
   - a key light, cool left and warm right rims, and a top softbox
   - three emissive strips with `visible_camera = False` and `visible_shadow = False`
   - AgX "Medium High Contrast" and 16-bit PNG output
   - `transmission_factor = 0` on lights
3. **Place the strips for the reflections**, not for the light. Polished surfaces show what they reflect. Orbit the camera in the viewport (or render 3 angles) and move the strips until a clean highlight line runs along each chamfer.
4. **Materials** (table in `references/materials.md`). Use Principled BSDF only, so the look exports to glTF too.
   - Glass: transmission 1, roughness 0–0.05, IOR 1.5, `use_raytrace_refraction = True`, render method DITHERED.
   - Metals: metallic 1, roughness 0.15–0.3, plus micro-texture.
   - Plastics: roughness 0.25–0.55, with a coat on gloss plastics.
5. **Colour:** set the AgX view transform and look `AgX - Medium High Contrast`. Grade gently in the edit, never in the shaders.
6. **Engine settings.**
   - EEVEE: `scene.eevee.use_raytracing = True`, 32 samples (64 for hero stills), motion blur on.
   - Cycles: 48 samples, `scene.cycles.denoising_use_gpu = True` (it took a worker from 29 to 18 s/frame), and render at 1440p and upscale when time matters.
7. **Benchmark:** time one real 4K frame on each farm machine and record it in AGENTS.md. Simplify if it exceeds the budget.

## Quality bar

- [ ] View transform AgX with a named look; no Standard or Filmic.
- [ ] No pure-black glass, chrome or screen glass: each shows at least one softbox reflection.
- [ ] Roughness differs between at least 3 surface types; no material at exactly 0 unless intentional.
- [ ] Highlights do not clip on the product (check the brightest pixels in a 16-bit still; small specular glints may).
- [ ] Shadows: a visible contact shadow under the product; no light leaks through the floor.
- [ ] Rims separate the silhouette from the background on both sides in hero shots.
- [ ] Camera is inside the backdrop at every frame (outside renders black).
- [ ] 4K s/frame recorded for each machine and within the budget in AGENTS.md.

## Common mistakes

- **Glass renders black or grey in EEVEE.** Raytrace refraction is off, or there is nothing bright to refract. Turn on `use_raytrace_refraction` and add strips.
- **Softbox strips visible in frame.** Set `visible_camera = False` and keep them on, so they still show in reflections.
- **White speckles on a screen behind glass.** A light behind the product shines through the transmissive cover. Set `transmission_factor = 0` on the lights.
- **Scenes lit only by emissive planes go dark in EEVEE**, while Cycles looks fine. Pair every emissive strip with a real area light for illumination.
- **A backlight near a mirror floor** blew the floor out to a white slab. Raise it or move it behind the set. A planar light probe made the floor dark, so test before keeping one.
- **Water rendered as an opaque grey blob.** Set the material thickness mode to SLAB, not SPHERE, for FLIP meshes.
- **Grading in shaders** (boosted saturation, curves in nodes) breaks consistency across shots. Keep shaders physical and grade once in the edit.

## Verify before done

1. Show the `AUDIT` output before and after the fixes (no remaining glass warnings).
2. Render 3 stills (3/4, front, macro) and look at them: reflections on chamfers, no black glass, no clipped faces.
3. Show the 4K s/frame benchmark for each machine.
4. For a client: a before/after pair at the same frame.

## Handover

- `models/world.blend` (studio) and `lib/mats.py` (material recipes).
- Proof stills, the benchmark table, and the light list (name, type, power, colour, purpose).

## Examples

1. "The watch looks plastic and the glass is black." Runs the audit, fixes refraction, adds strips, varies roughness, and shows a before/after.
2. "Set up a dark premium studio for the soundbar film." Builds the rig sized to the bar, a blue accent on the right rim, and a 4K benchmark on both machines.
3. "Jewellery close-ups: EEVEE or Cycles?" Recommends Cycles at 1440p, 48 samples with GPU denoise, then upscale to 4K; shows the timing.
4. "Give me material settings for brushed aluminium and frosted glass." Gives exact Principled values and micro-texture nodes from the table.

## References

- `references/materials.md`: material recipes, light rig values, EEVEE vs Cycles decision guide.
- `references/sources.md`: sources.
- `scripts/studio_rig.py`: rig plus audit, tested on Blender 5.3 (EEVEE).
