# Materials, light rig, engine choice

## Principled BSDF recipes (linear colours)
| Surface | Base | Metallic | Roughness | Other |
|---|---|---|---|---|
| Polished steel | (0.6, 0.6, 0.62) | 1 | 0.12–0.18 | — |
| Brushed steel | (0.6, 0.6, 0.62) | 1 | 0.18–0.3 | Wave texture (scale 60–120) → colour ramp on base/roughness, or Anisotropic 0.5–0.8 |
| Gunmetal | (0.022, 0.023, 0.025) | 0.45 | 0.36 | Coat 0.25, coat roughness 0.08 |
| Gold | (1.0, 0.72, 0.32) | 1 | 0.15–0.3 | — |
| Brass | (0.8, 0.55, 0.25) | 1 | 0.2–0.3 | Micro-noise in roughness |
| Gloss black plastic | (0.006, 0.006, 0.007) | 0 | 0.06 | Coat 1.0, coat roughness 0.02 |
| Matte plastic | (0.03, 0.03, 0.032) | 0 | 0.45–0.55 | Fine noise ±0.05 on roughness |
| White plastic / ceramic | (0.75–0.85) | 0 | 0.25–0.3 | Coat 0.5–1.0 |
| Rubber / silicone | (0.02) | 0 | 0.55–0.65 | No coat |
| Glass | (0.95, 0.97, 1.0) | 0 | 0–0.05 | Transmission 1, IOR 1.5, **raytrace refraction on**, DITHERED |
| Frosted glass | (0.95, 0.97, 1.0) | 0 | 0.25–0.4 | Transmission 1, IOR 1.5, raytrace refraction on |
| Gem | tint | 0 | 0 | Transmission 1, IOR 1.6–2.4, flat shading on low-subdivision geometry; Cycles for real dispersion/caustics |
| Water | (0.9, 0.95, 1.0) | 0 | 0.02 | Transmission 1, IOR 1.333, thickness SLAB |
| Wood | ramp dark→light | 0 | 0.45–0.55 | Wave texture scale 14, distortion 6 |
| Screen | black | 0 | 0.05 | Emission 2–3 from the UI image (sequence) |
| Fabric (speaker grille) | dark | 0 | 0.8 | Sheen 0.3–0.5; holes as geometry/instances close up |

Micro-texture is what holds a 4K close-up: brushing, fine noise in roughness, faint fingerprints only if the brief wants realism over perfection.

## Studio rig (scaled to subject size S in metres)
| Light | Position (× S from centre) | Area size | Purpose |
|---|---|---|---|
| Key | (1.4, −1.8, 1.8) | 1.2 S | Shape and main highlight |
| Rim left (cool 0.7/0.8/1.0) | (−2.0, 1.0, 1.0) | 0.8 S | Separate silhouette |
| Rim right (warm 1.0/0.85/0.7) | (2.0, 1.3, 0.8) | 0.8 S | Separate silhouette, warmth |
| Top softbox | (0, 0, 2.4) | 2 S | Top-face sheen, soft fill |
| Strips L/R/top (emission 6–9) | around, hidden from camera | long thin planes | Reflections along edges |
| Front strip | behind camera, high | wide thin | Reflection across front faces of gloss products |
Area light power scales with distance squared: when the subject is 10× bigger, lights need ~100× the watts.

## EEVEE vs Cycles
| Use EEVEE when | Use Cycles when |
|---|---|
| Films with many frames (4K in ~10–15 s/frame on a laptop GPU) | Jewellery, gems, caustics, deep glass stacks |
| Product is opaque or simple glass | Lighting relies mostly on emissive planes |
| Overnight farm budget is tight | Stills or short hero shots |
Measured: EEVEE 4K 32 spp ≈ 7–17 s/frame (scene-dependent) on a laptop M-series GPU and a 4 GB RTX laptop; Cycles 1440p 48 spp ≈ 18 s (RTX, GPU denoise) and ≈ 35 s (M-series).

## AgX looks (exact names)
`AgX - Punchy`, `AgX - Greyscale`, `AgX - Very High Contrast`, `AgX - High Contrast`, `AgX - Medium High Contrast`, `AgX - Base Contrast`, `AgX - Medium Low Contrast`, `AgX - Low Contrast`, `AgX - Very Low Contrast`. Products: Medium High Contrast; soft lifestyle: Base Contrast.
