---
name: motion-logo-intro
description: Designs and animates a logo intro, logo sting or animated logo reveal (2 to 6 s) for videos, YouTube channels, films, presentations and websites, with a matching sound logo. Delivers a ProRes master, an alpha version for overlays, short and long variants, a 9:16 version and an optional Lottie for the web. Use when the user asks for an animated logo, logo intro, logo reveal, logo sting, channel intro, intro animation, outro/end card with the logo, or "make my logo move".
license: MIT
metadata:
  author: Fruit Labs
  domain: motion-and-audio
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Animated logo intro

You get a short, confident logo animation that respects the logo's construction: it builds from the logo's own shapes, resolves cleanly on a held frame, and comes with a quiet sound logo. Default style is calm and premium (one idea, eased motion, no lens-flare packs), the direction a senior reviewer preferred over flashy intros. Files come as a ProRes master, an alpha version for overlays, a short sting, a 9:16 version and, if needed, a Lottie for the web.

## Intake

1. **Logo files:** vector (SVG/AI/PDF) with separate parts? Default: ask for SVG; never animate a JPEG logo (trace or rebuild it first, with the owner's approval).
2. **Where it plays:** video opener, end card, website, presentation? Default: video opener and end card.
3. **Length:** Default: 3 s main (2 s motion + 1 s hold), 1.5 s sting, 5 s long version.
4. **Mood:** Default: calm, premium, minimal; motion derived from the logo's geometry (draw-on, mask reveal, assemble, light sweep).
5. **Background:** Default: brand dark or white solid plus an alpha version.
6. **Sound:** Default: a soft sound logo (airy whoosh into a low soft hit, or a muted pluck if the brand wants tonal) — no bright chimes or bells unless asked.

## Output levels

- **quick:** one 3 s animation, 1920x1080, H.264 + ProRes.
- **standard (default):** 3 concept sketches (frames), one chosen and animated; 3 s main + 1.5 s sting; alpha version; sound logo; 9:16 version.
- **detailed:** standard plus 4K masters, a 5 s long version, end-card version with URL/handle, and a Lottie/dotLottie for the web.
- **expert:** detailed plus a motion-identity sheet (easing, timing, transitions in brand terms) so other editors can reuse the style.
- **Audience:** `beginner` explains why the motion fits the brand; `pro` gets files and specs; `client-ready` adds a concepts board and a usage guide.

## Workflow

1. **Study the logo.** List its parts (mark, wordmark, tagline), its geometry (circles, strokes, grid), and what it means. The animation should come from these.
2. **Three concepts as frames.** For each: a 4-frame strip (start, mid, resolve, hold) and one line of intent. Typical concepts:
   - Draw-on: strokes trace the mark, wordmark fades/slides in after (stagger 4–6 frames).
   - Mask reveal: a light sweep or a shape wipes the logo in; a soft specular pass across it.
   - Assemble: parts glide in on eased paths and lock with a small settle (overshoot ≤ 3 %).
   Get the user's pick (gate 1).
3. **Animatic.** Block timing at 30 fps: motion 1.5–2.5 s, then hold ≥ 1 s on the final logo. Resolve on a music/sound accent.
4. **Animate** (After Effects with shape layers from the SVG, or code: SVG/CSS driven by `?t=` and rendered with `motion-2d-explainer/scripts/render_frames.sh`; or Blender for 3D logos). Rules:
   - Never distort the logo (no non-uniform scale, no altered proportions or colours) in the final frame.
   - Eased curves; motion blur on fast moves (AE motion blur or 180° shutter in 3D).
   - Final frame pixel-identical to the official logo (compare with an overlay).
5. **Sound logo.** 1–3 layers: soft whoosh peaking on the resolve, a low soft hit or sub swell, optional subtle texture. Peak-align on the resolve frame. Master −14 LUFS short-term isn't meaningful for 3 s; instead peak ≤ −1 dBTP and match the loudness of the video it opens.
6. **Variants.** Sting (1.5 s: start at the resolve minus 0.8 s), long (5 s with a slower build), 9:16 (logo at ~60 % width, centred in the safe area), end card (logo + URL/handle, hold 3–5 s).
7. **Export:**
   - Master: ProRes 422 HQ, 1920x1080 or 3840x2160, BT.709.
   - Alpha: ProRes 4444 with alpha (`-c:v prores_ks -profile:v 4 -pix_fmt yuva444p10le`) or a PNG sequence.
   - Web: H.264 1080p (`-crf 18 -pix_fmt yuv420p -movflags +faststart`), optional Lottie/dotLottie.

## Quality bar

- [ ] Final held frame matches the official logo exactly (overlay difference check shows no change).
- [ ] Logo usage rules respected (clear space, colours, no distortion).
- [ ] Main version ≤ 3 s motion + ≥ 1 s hold; sting ≤ 1.5 s.
- [ ] No flashes above three per second (WCAG 2.3.1).
- [ ] Sound peak-aligned to the resolve (±1 frame); true peak ≤ −1 dBTP; no bright chime unless requested.
- [ ] Alpha version composites cleanly on black and white (no dark/light fringes).
- [ ] 9:16 version keeps the logo inside the safe area.
- [ ] All files play in a standard player (ffprobe checked).

## Common mistakes

- **Generic template motion.** Particles and flares that ignore the logo. Derive motion from its shapes.
- **Too long.** Viewers skip 8 s intros. 3 s is plenty; the sting is often better.
- **Distorted final frame.** Squash-and-stretch left in the resolve. Compare to the source logo.
- **Fringes on alpha.** Premultiplied vs straight alpha mismatch. Export straight alpha in ProRes 4444 and test over black and white.
- **Loud sound logo.** It's louder than the video's music and startles viewers. Match levels to the content.
- **Raster logo scaled up.** Soft edges at 4K. Rebuild in vector first.

## Verify before done

1. Difference check of the final frame vs a same-size render of the official logo:
   `ffmpeg -sseof -0.1 -i logo_intro_3s.mov -update 1 -frames:v 1 last.png`, then
   `ffmpeg -i last.png -i logo_ref.png -filter_complex "[0]format=rgba[a];[1]format=rgba[b];[a][b]blend=all_mode=difference,format=gray,signalstats,metadata=print:key=lavfi.signalstats.YMAX" -f null - 2>&1 | grep YMAX`.
   YMAX ≤ 2 (of 255) means identical apart from codec rounding; larger means the resolve differs.
2. Composite the alpha version over black and white and look at edges: `ffmpeg -f lavfi -i color=white:s=1920x1080 -i logo_alpha.mov -filter_complex overlay -frames:v 1 on_white.png`.
3. Step through the resolve frame by frame with the sound.
4. `ffprobe` every deliverable (codec, size, fps, duration, alpha pixel format).

## Handover

- `logo_intro_3s.mov` (ProRes 422 HQ), `logo_intro_3s.mp4`, `logo_sting_1.5s.mov`, `logo_intro_alpha.mov` (ProRes 4444), `logo_intro_9x16.mp4`, `end_card.mov`, optional `.lottie`/`.json`.
- `sound_logo.wav` (48 kHz 24-bit), project files, a short usage note (where each version goes).

## Examples

1. "Animate my logo for the start of my YouTube videos." → 3 concepts, chosen 3 s intro + sting + alpha, sound logo.
2. "I need a logo reveal end card for our product films with the website URL." → 5 s end card, calm reveal, thin URL on the right, alpha version.
3. "Make a subtle animated logo for our website header." → Lottie/dotLottie draw-on animation, size-checked, MP4 fallback.
4. "Our intro is 10 seconds and people skip it, shorten it." → 3 s and 1.5 s versions from the existing motion, re-timed sound.

## References

- `references/concepts-and-timing.md`: concept patterns, timing tables, sound-logo recipes. Read before concepts.
- `references/export.md`: ProRes/alpha/Lottie export commands and checks.
- `references/sources.md`: URLs.
