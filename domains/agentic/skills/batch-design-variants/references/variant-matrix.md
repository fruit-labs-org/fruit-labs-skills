# Variant matrix playbook

## Axis libraries (pick 2–3 the user cares about)
| Discipline | Strong axes (visibly different levels) |
|---|---|
| Logo / mark | palette (warm/cool/mono) · mark shape (geometric/organic/letterform) · type (serif/sans/display) |
| Thumbnail / poster | layout (face-left/centre/split) · colour scheme (high-contrast/brand/dark) · text size (big 3-word/medium/none) |
| UI screen | density (compact/regular/airy) · nav pattern (top/side/bottom) · accent colour |
| 3D still | key-light angle (45°/side/back) · colour temperature (3200/5600/7500 K) · camera (wide/hero/macro) |
| Product photo / render | background (white/gradient/lifestyle) · angle · props (none/minimal/styled) |
| AI image | style preset · composition prompt · aspect ratio. The seed stays fixed. |
| Copy | angle (benefit/fear/curiosity) · length (5/10/20 words) · voice (plain/playful) |

## Covering 3+ axes without a full grid
A full grid of 3 axes × 3 levels is 27 tiles, which is too many for one sheet. Use a 9-row set that covers every pair of levels at least once:

| run | A | B | C |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 1 | 2 | 2 |
| 3 | 1 | 3 | 3 |
| 4 | 2 | 1 | 2 |
| 5 | 2 | 2 | 3 |
| 6 | 2 | 3 | 1 |
| 7 | 3 | 1 | 3 |
| 8 | 3 | 2 | 1 |
| 9 | 3 | 3 | 2 |

Every pair of levels of A and B, A and C, and B and C appears exactly once (an orthogonal array). With 4 axes of 3 levels, add a 4th column (1,2,3,3,1,2,2,3,1). That still takes 9 runs.

## Manifest: `variants/variants.csv`
```
id,palette,shape,seed,generator,version,params,file
v01,warm,circle,1001,render.py,2026-12-18,"size=800x600",round1/v01_warm_circle_s1001.png
```
- One row per tile. Never edit the file by hand after generating: regenerate it from the script that made the images.
- Keep the generator's version or model ID. A model update changes outputs even with the same seed.

## Seeds
- **Round 1:** one seed for all tiles, so only the axes differ.
- **Robustness check** (expert level): run the winner's parameters with 3–5 seeds. If the look falls apart with other seeds, the winner was luck. Pick a more robust runner-up or fix the parameters.
- Deterministic renderers (code, HTML, 3D with a fixed sampler seed) reproduce exactly. Diffusion models reproduce only when the model, version, sampler, steps, size and seed all match.

## Scoring sheet (at the gate)
| Criterion (written before round 1) | v01 | v02 | … |
|---|---|---|---|
| Legible at 64 px | 3 | 1 | |
| On-brand colour | 2 | 3 | |
| Clear focal point | 3 | 2 | |
| Total | 8 | 6 | |
Score 1–3 each. Break ties with the user's gut pick and record it as a decision.

## Contact sheet tips
- Use tiles of at least 200 px for review, plus one sheet at the real display size (64–160 px) for icons and thumbnails.
- Make a dark and a light background sheet when the asset sits on both.
- Show 9–12 tiles per sheet for decisions and up to 24 for an overview. Split anything bigger (`--max` guards this).
- For a client, rename to letters in a copy folder and keep the key in the project.

## Commands (direct, if not using the script)
- ImageMagick 7: `magick montage -label '%t' -tile 3x -geometry 320x320+8+8 -background '#202020' -title "Round 1" round1/*.png sheet.png` (on IM6 the command is `montage`)
- ffmpeg, for same-size frames in a numbered sequence: `ffmpeg -framerate 1 -i f%04d.png -vf "tile=3x3:padding=8:margin=8" -frames:v 1 sheet.png`
