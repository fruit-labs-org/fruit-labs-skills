---
name: video-advanced-edit
description: Takes a film or commercial edit to a high-end finish: colour grading with a node/look plan, motion graphics and animated titles, layered sound design with SFX and music on a bar grid, and a mastered deliverable set. Use when the user asks for a "cinematic edit", "colour grade", "film look", "motion graphics", "sound design", "make it feel premium", a brand film, product film, trailer, commercial or music-video finish, or wants an edit taken "to the next level".
license: MIT
metadata:
  author: Fruit Labs
  domain: video-editor
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Advanced edit: grading, motion graphics, sound design

You get a premium finish: a deliberate grade that is consistent shot to shot, motion graphics that carry information without noise, and a sound design where every important visual moment is felt. Proven on 60–110 s 4K product films. The standard is the one senior reviewers asked for: simple and elegant like Apple ads, fewer transitions, softer music under clear SFX, titles on the right in a thin font.

## Intake
1. **Reference:** 1–3 reference films or stills for the look and pace? Default: a clean, natural premium look (gentle contrast, true whites, soft highlight roll-off).
2. **Locked picture?** Default: lock the cut before grading and sound; changes after lock cost a re-conform.
3. **Music:** licensed track chosen? Default: propose 3 calm candidates; cut to the chosen track's bar grid.
4. **Text and claims:** exact on-screen copy, checked against an official source? Default: scrape the official product/brand page and quote it; never invent specs.
5. **Deliverables:** default = 4K ProRes 422 HQ master, YouTube 4K H.264, 1080p social, a 9:16 cut-down only on request.
6. **Mix target:** default −14 LUFS integrated, ≤ −1 dBTP; stems delivered.

## Output levels
- **quick:** one look LUT/curve on the whole cut, titles, music bed, 1080p export.
- **standard (default):** per-shot correction + scene look, motion titles, music on the bar grid with ~15 SFX/min, ducking, ProRes master + H.264.
- **detailed:** standard + secondaries (skin, sky, product colour), parallax/transition design, stems and cue sheet, 9:16 version.
- **expert:** detailed + HDR/SDR trim pass or ACES pipeline, M&E stems, delivery QC report.
- **Audience:** `beginner` explains each layer; `pro` gets node trees, cue sheets, settings; `client-ready` gets review links with timecoded change list.

## Workflow
1. **Lock picture.** Export an EDL/XML and a reference H.264 with burnt-in timecode. Count frames; write the length into `docs/SHOTS.md` (global frame ranges, titles, SFX notes per shot).
2. **Music grid.** BPM → beat = `fps*60/BPM` frames, bar = 4 beats. Cut major changes on bar lines; mark hits (drop, final hit, end-card hold) in the shot list. If the picture was built on another tempo, re-time keyframes, not the edit (see `references/grade-and-sound.md`).
3. **Colour (two passes).**
   - Correct: exposure, white balance, contrast per shot with scopes.
   - Look: one scene look (curve + gentle split-tone); product/brand colours checked against the reference with a secondary qualifier.
   - Grade in 16-bit or 32-bit float; export a still per shot as a contact sheet and compare side by side.
4. **Motion graphics.** Build titles as HTML/CSS or in After Effects/Fusion/Motion; render with alpha (ProRes 4444 or PNG). Rules: right side, thin font, one title + one subtitle, ease-out 0.4 s fades or a 20–40 px slide, no per-letter animation, hold ≥ 2 s per 5 words.
5. **Transitions.** Default straight cuts on the bar. Where a transition helps, use a motivated one: a foreground element wiping the lens with the camera moving the same direction across the cut (parallax wipe, 6 frames each side). At most one style per film.
6. **Sound design.** From the shot list, place SFX frame-accurately: whooshes on camera moves, impacts on landings and drops, sub booms under the big moments, real recorded sounds for real actions (water, metal, clicks). No tonal chimes/bells/shimmers unless asked. About 15 SFX per minute. Sidechain-duck music 3–9 dB under hits. Use `film-music-sfx` (`scripts/sfx_mix.py`) for a scripted, repeatable mix.
7. **Mix and master audio.** Music under the SFX (SFX 3–6 dB over the local music peak at hits), VO on top with music ducked ~6 dB; −14 LUFS, ≤ −1 dBTP; deliver stems.
8. **Master and deliver** with `ffmpeg-finishing-master` or the NLE: ProRes 422 HQ master, H.264 4K and 1080p.
9. **Review gates:** stills with titles → full cut with temp mix → final. Get an OK at each gate before spending hours.

## Quality bar
- [ ] Every shot within a scene matches (contact-sheet check), whites neutral, skin on the vectorscope skin line, brand colours within the reference.
- [ ] No clipped highlights on hero surfaces; no banding (graded at ≥16-bit).
- [ ] Cuts and hits land on the bar grid (frame numbers in the shot list match the timeline).
- [ ] ≤ 1 transition style; no gratuitous transitions.
- [ ] Titles: right side, thin font, ≤ 2 lines, spelled and quoted exactly from the verified source.
- [ ] SFX: ~15/min, every hit audible 3–6 dB over the ducked music, no tonal chimes/bells/shimmers (unless requested).
- [ ] Loudness −14 LUFS ±0.5, true peak ≤ −1 dBTP; stems sum to the mix.
- [ ] Master ProRes 422 HQ, BT.709 tagged; deliveries match platform specs.

## Common mistakes
- **Grading an unlocked cut.** Every change breaks the grade. Fix: lock first, re-conform only from XML.
- **Look over correction.** A LUT on unbalanced shots amplifies the mismatch. Fix: correct, match, then look.
- **Over-designed motion.** Bouncing, spinning text reads cheap. Fix: fade or short slide, thin type, lots of space.
- **Music fighting the SFX.** Reviewer note "music too loud and distracting". Fix: duck under hits, keep music under SFX, choose softer tracks.
- **Tonal sparkle SFX** on every reveal. They clash with the music key and sound cheap. Fix: non-tonal whoosh/impact/foley.
- **Retiming with frame remapping** breaks image-sequence lookups (screens go magenta in 3D/compositing). Fix: scale keyframes and handles.
- **Fake claims in titles.** Fix: quote the official page; keep the URL in the shot list.

## Verify before done
- Contact sheet of one still per shot (graded) and look at it.
- Stills at each title midpoint; one at phone size.
- Loudness report and a printed "SFX over music" dB per key hit.
- Play the master start to end in VLC with headphones; list anything off.

## Handover
- Master, deliveries, stems (music, SFX by group, VO), cue sheet CSV, `SHOTS.md`, grade notes/LUT, title source files and fonts, music licence and credit.

## Examples
- "Grade this product film like an Apple ad and add sound design." → corrected + gentle premium look, ~15 SFX/min on the grid, ducked music, master + stems.
- "Add motion titles for the five features; keep it minimal." → right-side thin titles with 0.4 s fades, verified copy, rendered with alpha and placed on the bar grid.
- "The music is 100 BPM but the edit was cut at 120 — fix the timing." → keyframes re-timed ×1.2, new frame map in `SHOTS.md`, SFX re-placed.
- "Make the transitions feel smoother." → fewer transitions; one parallax foreground wipe style where motivated.

## References
- `references/grade-and-sound.md`: grade node plan, look numbers, SFX layering per event, ducking values, retime maths; read during steps 2–7.
- `references/sources.md`: sources.
- Related: `ffmpeg-finishing-master`, `film-music-sfx`, `motion-2d-explainer`.
