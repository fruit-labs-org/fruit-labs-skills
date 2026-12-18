---
name: motion-2d-explainer
description: Plans and produces 2D explainer videos and motion graphics (30 s to 3 min) for products, apps, services and processes. Covers the one-message brief, script, storyboard and styleframes, an animatic timed to voiceover and music, animation in After Effects or in code (Remotion/HTML-SVG rendered to frames), kinetic type, icons and UI mockups, and delivery in 16:9, 9:16 and 1:1. Use when the user asks for an explainer video, animated explainer, motion graphics, "animate this process", a product walkthrough animation, kinetic typography, an animated infographic, or a Lottie animation for a website.
license: MIT
metadata:
  author: Fruit Labs
  domain: motion-and-audio
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# 2D explainer and motion graphics

You get an explainer that says one thing clearly: a tight script, a storyboard the client approves before animation, an animatic locked to the voiceover, then clean, calm animation with consistent easing, readable type and a soft soundtrack. The look follows a "simple and elegant" brief by default (few elements, few transitions, generous space, thin right-aligned titles), which a senior reviewer consistently preferred over busy, effect-heavy motion.

## Intake

1. **The one message and the audience?** Default: one sentence the viewer should remember, for a non-expert audience.
2. **Length and placement?** Default: 60 s for a website/landing page; 30 s cut-down for social; 9:16 version if it goes to reels.
3. **Brand kit?** Default: the client's logo, 2–3 colours, one typeface family; otherwise a neutral system (white/near-black, one accent, a clean sans).
4. **Style?** Default: flat 2D with soft shadows, UI mockups and icons; no characters unless asked (characters triple the effort).
5. **Voiceover?** Default: yes, one AI voice (see ai-voiceover), calm pace ~145 wpm.
6. **Tool?** Default: After Effects if the user has it; otherwise code-driven (Remotion or HTML/SVG/CSS frames) so an agent can build and render it headlessly.
7. **Web animation (Lottie) needed?** Default: no; yes only if the client wants an in-page animation.

## Output levels

- **quick:** script + 6–8 frame storyboard (stills) + a simple kinetic-type animatic.
- **standard (default):** script, storyboard, 2 styleframes, animatic with VO and music, final 16:9 animation, captions file.
- **detailed:** standard plus 9:16 and 1:1 versions re-composed (not just cropped), a 15 s cut-down, and a thumbnail.
- **expert:** detailed plus a reusable motion system (easing curves, durations, transitions, type scale), Lottie exports for the web, and project files organised for handover.
- **Audience:** `beginner` gets the process explained; `pro` gets files and specs; `client-ready` adds approval boards for each gate.

## Workflow

1. **Brief (1 page):** message, audience, call to action, length, formats, mandatory items (logo, legal lines).
2. **Script:** problem → solution → how it works (3 steps max) → proof → call to action. ~145 words per minute of VO. Read it aloud with a timer.
3. **Storyboard:** one frame per VO sentence, with on-screen text (≤ 6 words per frame) and the motion idea. Get approval (gate 1).
4. **Styleframes:** 2 finished-looking frames at 1920x1080 to lock colour, type and icon style. Approval (gate 2).
5. **Animatic:** generate the VO once (ai-voiceover), place the storyboard frames on its timing, add a temp music bed. Lock timing (gate 3). Cut on music bars where possible (beat = fps × 60 / BPM frames).
6. **Animate:**
   - After Effects: one comp per scene, shared precomps for logo and UI, consistent easing (e.g. ease-out 70 % for entrances, ease-in for exits), 12–18 frame entrances at 30 fps.
   - Code: Remotion composition per scene, render `npx remotion render src/index.ts Main out/explainer.mov --codec=prores --prores-profile=hq`; or a time-driven HTML/SVG/CSS page (every visual computed from `?t=`) rendered with `scripts/render_frames.sh scene.html out/ 3 30` → PNG frames + ProRes 422 HQ (see `examples/kinetic_title.html`; ~2–3 s per frame, so best for titles and short scenes).
   - Transitions: straight cuts or one consistent move (a push or a match-cut). Avoid a different transition per scene.
7. **Sound:** music soft and under the VO (ducked −6 dB under speech); a few UI ticks and soft whooshes on key moves, no tonal chimes. Master −14 LUFS for web (film-music-sfx).
8. **Versions:** re-compose 9:16 and 1:1 (move elements, don't crop); keep text inside safe zones.
9. **Captions:** SRT from the VO script (subtitles-translation).
10. **Export:** ProRes 422 HQ master, H.264 1080p for web (CRF 18, `-pix_fmt yuv420p -movflags +faststart`), per-platform copies.

## Quality bar

- [ ] One clear message; a stranger can repeat it after one viewing.
- [ ] Every on-screen text is readable: ≥ 2 s on screen per short line, ≥ 36 px at 1080p, contrast ≥ 4.5:1 (WCAG 2.2 AA).
- [ ] No more than three flashes in any one second (WCAG 2.3.1).
- [ ] Consistent easing and timing system; no linear moves except deliberate ones.
- [ ] VO, music and SFX mixed to −14 LUFS ±0.5, true peak ≤ −1 dBTP; music under the VO.
- [ ] Captions provided and checked.
- [ ] Brand colours, logo and spellings match the brand kit.
- [ ] 9:16 and 1:1 versions re-composed with text in safe zones.
- [ ] Each gate (storyboard, styleframes, animatic) approved before the next step.

## Common mistakes

- **Animating before the script is locked.** Every VO change re-times everything. Lock the animatic first.
- **Too much text.** Viewers can't read and listen at once. Keep on-screen text to keywords; the VO carries sentences.
- **Different transition in every scene.** Looks amateur and busy. Pick one transition language.
- **Linear or default easing.** Feels robotic. Use eased curves and overlap actions by 2–4 frames.
- **Cropping 16:9 into 9:16.** Cuts off text and UI. Re-compose.
- **Music fighting the VO.** Use calm, sparse music and duck it.
- **Lottie with unsupported effects.** Not every After Effects feature exports to Lottie; preview exports early.

## Verify before done

1. Watch the full export once at normal speed with sound, once muted (does it still make sense with captions?).
2. Export frames at every scene's midpoint (`ffmpeg -ss T -i out.mp4 -frames:v 1 sNN.png`) and check text, safe zones, alignment.
3. Measure loudness: `ffmpeg -nostats -i out.mp4 -af ebur128=peak=true -f null -`.
4. Check the file specs with `ffprobe` (resolution, fps, codec, duration).
5. Compare against the brief: message, call to action, mandatory items.

## Handover

- Masters (ProRes) and web copies per format, 15 s cut-down, thumbnail, SRT.
- Project files (AE project with collected assets, or the code repo), fonts list and licences, music/VO credits.
- Script, storyboard and styleframes as PDFs.

## Examples

1. "Make a 60-second explainer for our invoicing app." → script, storyboard, styleframes, animatic with VO, final 16:9 + 9:16, captions.
2. "Animate this 3-step process as motion graphics for LinkedIn." → 30 s 1:1 kinetic-type animation with icons, soft music, captions.
3. "I need a Lottie animation of our onboarding flow for the website." → animated UI sequence exported as Lottie/dotLottie, size checked, MP4 fallback.
4. "Turn this blog post into a short animated explainer." → one-message script, 6-frame storyboard, 45 s animation.

## References

- `references/motion-system.md`: timing, easing, type scale, transitions, safe zones. Read before animating.
- `references/tools.md`: After Effects, Remotion, HTML/SVG frames, Lottie export notes and commands.
- `references/sources.md`: URLs.
- `scripts/render_frames.sh`: HTML animation → PNG sequence → ProRes (tested, 90 frames).
- `examples/kinetic_title.html`: time-driven right-aligned thin title with eased entrance and 0.4 s fade-out.
