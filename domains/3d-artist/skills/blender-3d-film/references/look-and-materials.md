# Look, lighting and materials

## Studio
- **Dark product studio:**
  - curved backdrop (a large inward-facing cylinder) or an infinite floor
  - floor: base 0.012, roughness 0.22, coat 0.6, for soft reflections
  - world nearly black (0.004)
- **Lights:** area key (front-side, high), two coloured rims (cool left, warm right), and a large top softbox.
- **Emissive softbox strips** (planes, emission 6–9, `visible_camera=False`, `visible_shadow=False`). Glass, chrome and metal look black without something bright to reflect.
- **Colour:** AgX view transform with the "Medium High Contrast" look. Grade gently in the edit, never in the shader.

## Materials (Principled BSDF)
| Surface | Settings |
|---|---|
| Brushed steel | metallic 1, roughness 0.18–0.3, wave texture (scale 60–120) driving a colour ramp for the grain |
| Gold / brass | base (1, .72, .32) / (.8, .55, .25), metallic 1, roughness 0.15–0.3 |
| Glass | transmission 1, roughness 0–0.05, IOR 1.5, **`use_raytrace_refraction=True`**, render method DITHERED |
| Gem | transmission 1, IOR 1.6, flat shading on a low-subdivision ico sphere |
| Ceramic / plastic | roughness 0.25–0.3, coat 0.5–1.0 |
| Rubber | roughness 0.55, no coat |
| Wood | wave texture (scale 14, distortion 6) driving a colour ramp from dark to light wood |
| Screen | black base, emission 2–3 with the UI image sequence |

## Realism checklist (the user rejects anything that looks "Roblox")
- Bevel every hard edge: bevel modifier with 3 segments, width 0.5–5 % of the object size.
- Subdivision on organic shapes, plus smooth shading.
- Real contact with the ground: no floating, no intersections.
- Fine micro-detail (grain, texture) so the 4K image holds up.
- Motion blur on. Depth of field on hero close-ups (f/2.8–4).
- Cameras move slowly and with purpose. There are at most 1–2 transitions per 10 s, and clean cuts or fades beat flashy wipes.

## Water (Mantaflow FLIP)
- Domain resolution 160–200 for a hero splash. Bake the cache on the Mac and point the farm copy at the cache on the share.
- Shift splash SFX to the frame where the water really hits. Check this after the bake.
