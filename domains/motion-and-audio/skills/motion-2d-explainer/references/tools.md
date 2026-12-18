# Tools and commands

## Decision guide
| Use | When |
|---|---|
| After Effects | The user has it and will maintain the project; character rigs; complex shape animation; Lottie export |
| Remotion (React) | An agent builds it from code; data-driven or templated videos; many versions |
| HTML/SVG/CSS + headless Chrome frames | No Node project wanted; simple kinetic type; full control with the same tools as the title cards |
| Blender (Grease Pencil / 2D in 3D) | Mixed 2D/3D looks; the 3D pipeline is already set up |

## Remotion
- Render: `npx remotion render <entry> <composition-id> <output> [--codec=h264|h265|prores|...] [--prores-profile=hq|4444|...] [--image-format=png|jpeg] [--concurrency=50%]`.
- Default codec H.264; ProRes profile default `hq`; `--image-format=png` for transparency (JPEG has none).
- Licence: Remotion has its own licence; companies may need a company licence (`--license-key`). Check before commercial work.

## HTML frames with headless Chrome
1. Build the animation as a page driven by a `?t=<seconds>` query (all motion computed from t, no CSS timers).
2. Loop t over frames and screenshot each with the same Chrome flags as `render_html_png.sh` (youtube-thumbnail-design): `--headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1920,1080 --screenshot=f/00001.png "file:///abs/page.html?t=0.0333"`.
3. Assemble: `ffmpeg -framerate 30 -i f/%05d.png -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le master.mov`.
`scripts/render_frames.sh page.html out/ <seconds> [fps] [w] [h]` does steps 2–3 (tested: 90 frames at 1280x720 in about 4 min on a laptop, ~2.7 s per frame). Slow (one Chrome launch per frame) but deterministic: fine for titles, stings and 10–30 s sequences; use Remotion for long pieces.

## After Effects → Lottie
- LottieFiles for After Effects plugin exports Lottie JSON, optimised JSON, dotLottie and TGS. dotLottie bundles images and multiple animations and is smaller.
- Bodymovin needs "Allow Scripts to Write Files and Access Network"; reports in late 2026 of export failures on newer AE builds, so prefer the LottieFiles plugin.
- Only part of AE's feature set maps to Lottie (avoid most effects, expressions-heavy rigs, 3D layers); preview the export early and often.

## Web export
- H.264 1080p: `ffmpeg -i master.mov -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart web.mp4`.
- Re-check loudness after mixing (−14 LUFS for web).
