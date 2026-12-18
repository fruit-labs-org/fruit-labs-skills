---
name: ai-upscale-4k
description: Decides whether to render a 3D animation below 4K and AI-upscale it, and runs the upscale. Uses a measured 720p-to-4K test with Real-ESRGAN (animevideov3 x3 vs x4plus vs Lanczos vs native 4K). Recommends rendering at 1080p with a x2 upscale, keeping all text as native 4K overlays, and staying native for micro-texture hero shots. Runs Real-ESRGAN ncnn-vulkan on a GPU machine over SSH, with comparison crops. Use it when the user asks to upscale a render or video to 4K, render faster at lower resolution, compare AI upscalers, or asks whether AI upscaling is good enough.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Render low, AI-upscale to 4K

You get a 4K deliverable in a fraction of the native render time, and a frank answer on where it falls short. The method comes from a measured test (December 2026). A 10 s clip with 12 models, glass, metal, wood and 3D text was rendered at 720p in EEVEE and upscaled with Real-ESRGAN on a 4 GB RTX laptop. It was compared crop-for-crop with a native 4K render, Real-ESRGAN x4plus and plain Lanczos.

## The measured result

| Route | Time (300 frames) | Quality |
|---|---|---|
| Native 4K | ~15.4 s/frame on a laptop Apple GPU; ~40 min on 2 machines | Reference |
| 720p + `realesr-animevideov3` x3 | 8 min render (2.9 s/frame) + 89 s upscale | Big shapes, reflections, glass and large text clean. Tiny text garbled. Fine texture (ribs, floor grain) smoothed, slightly plastic |
| 720p + `realesrgan-x4plus` x4, downscaled | ~9 s/frame to upscale | Over-sharpened, heavy edges. Not worth it |
| 720p + Lanczos | instant | Visibly soft |

**Recommendation:**
- Render the 3D at **1080p and upscale x2**. It keeps most of the texture and should be about 2–3× faster than native 4K. That figure is estimated from the measured 720p and 4K costs; 1080p itself was not timed.
- **Never upscale text.** Render titles as native 4K overlays and composite them in the edit.
- Use **native 4K** (or Cycles 1440p) for hero close-ups with micro-texture: watch dials, jewellery, fabric.

## Intake

| Question | Default |
|---|---|
| Is time the constraint, or quality? | Time. If the user says "quality over time", render native 4K |
| Fine text or micro-texture in the 3D? | Assume yes in hero shots, so those stay native |
| GPU machine for the upscaler? | A separate NVIDIA/AMD box over SSH; keep third-party AI binaries off the main laptop |
| Output? | 3840x2160 16-bit PNG frames for the edit; HEVC 10-bit preview |

## Output levels

- **quick**: the recommendation from the table above, plus the time estimate for the user's frame count.
- **standard** (default): upscale the frames x2 from 1080p, build comparison crops on 3 frames, give the go/no-go.
- **detailed**: standard plus a per-shot decision (upscale vs native), an A/B preview video, and text overlays at native 4K.
- **expert**: detailed plus a model comparison on the user's footage (animevideov3 x2/x3, general-x4v3, Lanczos) and a temporal check for flicker.
- **Audience:** `beginner` sees crops with labels; `pro` gets timings and model flags; `client-ready` gets a 2x2 comparison image and one-line advice.

## Workflow

1. **Decide per shot.** Shots with big forms, reflections or motion blur can be upscaled. Close-ups with fine texture or text render native.
2. **Render low.** 1080p (or 720p for previews) with the same samples, motion blur and AgX as the final. Hide the 3D text, or move it to overlays.
3. **Upscale on the GPU box:**
   `UPSCALE_HOST=gpu-box REALESRGAN_DIR='C:\tools\realesrgan' scripts/upscale_remote.sh '<in_dir>' '<out_dir>' realesr-animevideov3 2`
   - Run the exe from its own folder, because it finds `models\` relative to the current directory.
   - Call the `.exe` directly; `.ps1` scripts may be blocked by the execution policy.
   - Frames travel over the farm share.
   - Use scale 2 for 1080p and scale 3 for 720p (720×3 = 2160 exactly).
4. **Compare** on 3 frames with text, fine texture and glass:
   `scripts/compare_crops.sh native4k.png ai.png second_ai.png|- low.png cmp.png 960x540+1440+810`
   The grid shows native, AI, second AI and Lanczos. Look at it at 100 %.
5. **Titles** go on as 4K overlays in the edit (`blender-3d-film/scripts/render_title.sh` and `export_master.sh`).
6. **Encode** on the main machine with ffmpeg: a ProRes master, or a HEVC 10-bit preview (`hevc_videotoolbox`, about 80 Mb/s).

## Quality bar

- [ ] Output frames are exactly 3840x2160 (720p×3 or 1080p×2); no non-integer scale.
- [ ] Frame count after upscale = frame count before.
- [ ] No text upscaled: all titles are native 4K overlays.
- [ ] Comparison crops reviewed at 100 % on at least 3 frames (text, texture, glass).
- [ ] No temporal flicker: scrub 30 frames of the upscaled sequence around a slow move.
- [ ] The user approved the route (native vs upscale) per shot.

## Common mistakes

- **Upscaling titles or UI.** Small text comes out garbled. Keep text native.
- **x4plus for "maximum quality".** It is slow (about 9 s/frame) and over-sharpened. animevideov3 is video-stable and fast.
- **720p for a final.** Fine textures go plastic. Use 1080p ×2 for finals and 720p for previews.
- **"models not found" from the upscaler.** It was run from another folder. `cd` into its folder first.
- **Installing AI binaries on the main laptop.** Keep them on the GPU box, so the main machine's toolset stays known.
- **Judging at fit-to-screen.** Differences only show at 100 % crops.

## Verify before done

1. Show `UPSCALE_DONE <n> files in <s>` and the input and output frame counts.
2. Show `ffprobe` of one output frame (3840x2160).
3. Show the 2x2 comparison image(s) and state the decision per shot.

## Handover

- Upscaled frames (or the master built from them), comparison images, the per-shot route table, and timings.

## Examples

1. "Can we render at 720p and AI-upscale to save time?" Gives the measured table and recommends 1080p ×2, text native, hero macro shots native.
2. "Upscale these 1080p frames to 4K on the GPU box." Runs animevideov3 ×2 over SSH, checks the counts, makes crops on 3 frames.
3. "The upscaled titles look broken." Explains why, re-renders the titles as 4K overlays, and re-exports.
4. "Compare upscalers on our footage." Runs animevideov3, x4plus and Lanczos on the same frames and builds a labelled 2x2 grid.

## References

- `references/upscale-test.md`: test setup, timings, observations, settings.
- `references/sources.md`: Real-ESRGAN sources and licences.
- Scripts: `upscale_remote.sh` (proven on the real test; needs an SSH host with Real-ESRGAN ncnn-vulkan, so only syntax-checked in this session), `compare_crops.sh` (tested with ffmpeg on generated frames).
