# The 720p → 4K test (December 2026)

## Setup
- Scene: 12 procedural models on a turntable (steel watch with emissive screen, plastic case, glass vase, gold bust, brass gear, ceramic mug, chrome sphere, green glass bottle, rubber dice, silver coin stack, crystal, wooden ring) + extruded 3D title, an emissive subtitle and a tiny "fine print" line. Camera: wide → push-in → settle on the title, 10 s, 30 fps.
- Look: EEVEE, 64 samples, raytracing, motion blur, AgX Medium High Contrast, 16-bit PNG. Softbox strips hidden from camera; glass with raytrace refraction.
- The scene script is `blender-3d-film/scripts/example_scene.py` (same scene, anonymised).
- Machines: laptop Apple GPU (main), 4 GB RTX 3050 laptop (upscale + second farm worker).

## Timings
| Step | Time |
|---|---|
| 720p render, 300 frames, 2 machines (farm, chunk 25) | 8 min 11 s |
| 720p on the Mac | 2.9 s/frame |
| Native 4K on the Mac | 15.4 s/frame (5.4× the 720p cost) |
| animevideov3 x3, 300 frames on the RTX | 89 s (~0.3 s/frame) |
| x4plus x4 | ~9 s/frame |

## Observations at 100 % crops
- Large title: clean in x3; edges slightly rounded vs native.
- Subtitle (medium text): readable, softer.
- Fine-print line: garbled in every upscale (letters merge) — the decisive failure.
- Glass bottle and chrome: reflections and refraction clean; highlights fine.
- Mug ribs, floor grain, brushed metal: smoothed, "plastic" look.
- x4plus: crunchy halos on edges; downscaling from 5120 did not hide them.
- Lanczos: uniformly soft; obvious next to native.

## Settings
- `realesrgan-ncnn-vulkan.exe -i <in> -o <out> -n realesr-animevideov3 -s 2|3 -f png -j 2:2:2`
- `-j load:proc:save` threads; 2:2:2 kept a 4 GB card busy without running out of memory at 720p input.
- 1080p input ×2 → 3840x2160; 720p input ×3 → 3840x2160.
- Preview encode: `ffmpeg -framerate 30 -i %06d.png -c:v hevc_videotoolbox -profile:v main10 -b:v 80M -tag:v hvc1 out.mp4`.

## Why 1080p ×2 is the recommendation
- Twice the source detail per output pixel compared with 720p ×3 keeps most micro-texture.
- Estimated ~2–3× faster than native 4K in EEVEE (interpolated from the measured 720p and 4K costs; not timed directly).
- Text is out of the equation because it is composited natively.
