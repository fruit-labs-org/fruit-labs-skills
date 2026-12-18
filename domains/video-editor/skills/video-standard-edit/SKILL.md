---
name: video-standard-edit
description: Edits a standard video of up to about 5 minutes from raw footage: selects and orders the takes, cuts on action and on the music, adds licensed music, simple titles and lower thirds, balanced colour correction and clean audio, then exports for YouTube or social. Use when the user asks to "edit my video", "cut this footage", "make a promo / event / product / vlog video", "add music and titles", "colour correct", a "rough cut" or "final cut", in any NLE (Premiere Pro, DaVinci Resolve, Final Cut) or with ffmpeg.
license: MIT
metadata:
  author: Fruit Labs
  domain: video-editor
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Standard video edit (up to 5 minutes)

You get a clean, well-paced edit that tells one story: a strong first 5 seconds, cuts that land on action or on the beat, music that sits under the voice, legible titles, consistent colour, and an export that matches the platform. The house standard is "simple and elegant, like an Apple ad": few transitions, soft music, titles on the right in a thin font, and nothing on screen that doesn't help the story.

## Intake
1. **Goal and audience:** what should the viewer do or feel at the end? Default: understand the one key message and remember the brand/name.
2. **Length and platform:** default 60–90 s for promos, under 5 min for explainers/events; 16:9 for YouTube, plus a 9:16 cut only if asked.
3. **Footage and voice:** is there a voice-over or interview to build on? Default: yes → cut the story from the voice first, then cover with b-roll.
4. **Music:** user-supplied or licensed library track? Default: one calm, licensed instrumental track; record artist, title and licence for the credit.
5. **Titles:** exact on-screen text and the brand font? Default: thin sans (weight 200–300), right-aligned, white, one line + one subtitle line.
6. **Deadline / review rounds:** default two rounds (rough cut, fine cut) before the final export.

## Output levels
- **quick:** one assembly with music and basic titles, a 1080p H.264 review file.
- **standard (default):** rough cut → fine cut, colour correction, audio clean-up and mix to −14 LUFS, titles, 1080p/4K H.264 export, project file.
- **detailed:** standard + a 9:16 cut-down, SRT captions, thumbnail frame picks, an edit decision list.
- **expert:** detailed + ProRes master (see `ffmpeg-finishing-master`), stems, archive with relinkable media.
- **Audience:** `beginner` = explain choices in plain words; `pro` = timecodes and settings; `client-ready` = review link + change list, no jargon.

## Workflow
1. **Organise.** Folders: `footage/`, `audio/music/`, `audio/vo/`, `graphics/`, `exports/`, `project/`. Name clips `A001_scene_take`. Make proxies for 4K/long-GOP footage (ProRes Proxy or the NLE's proxy workflow) when playback stutters.
2. **Log and select.** Watch everything once at 1.5x; mark selects (good performance, focus, stable). For interviews, transcribe (NLE text-based editing or Whisper) and cut on the transcript first.
3. **Paper edit.** Write the story beats in a table: `beat | message | shot | duration`. Hook in the first 3–5 s (the best shot or the strongest line), then context, proof, close/CTA.
4. **Music first for promos.** Find the BPM (`references/edit-craft.md`), set markers on bars; for a voice-led piece lay the VO first and fit the music under it.
5. **Assemble → rough cut.** Lay the spine (VO or music), then pictures. Target shot lengths: 2–4 s for promos, 4–8 s for calm/explainer, let interviews breathe.
6. **Fine cut.** Trim heads/tails by 2–6 frames, cut on action, match eyelines and screen direction, remove "ums" and repeated takes, J- and L-cuts for dialogue. Use straight cuts; at most a cross-dissolve for time passing and a fade from/to black at the ends.
7. **Colour correction** (in this order): fix exposure and white balance per clip with scopes (waveform 0–100 IRE, skin on the vectorscope skin line), match shots in a scene, then one gentle look for the whole piece. No heavy teal-orange.
8. **Audio:** dialogue normalised and EQ'd (high-pass ~80 Hz), noise reduction only as much as needed, music ducked 10–15 dB under speech, room tone to fill gaps, mix to about −14 LUFS integrated, true peak ≤ −1 dBTP.
9. **Titles and graphics:** right side, thin font, inside 90 % action-safe; 0.4 s fades; read time ≥ 2 s per 5 words. Lower thirds for names: name + role, two lines max.
10. **Review export:** 1080p H.264 with burnt-in timecode for client notes; collect notes as `timecode | note | done`.
11. **Final export:** H.264 High, BT.709, AAC 48 kHz (`ffmpeg-finishing-master` for an ffmpeg master and deliveries).

## Quality bar
- [ ] The first 5 s show the strongest image or line; no logo-only opening longer than 1.5 s.
- [ ] No jump cuts unless deliberate; no flash frames (step through every cut frame by frame).
- [ ] Transitions: straight cuts by default; ≤ 3 non-cut transitions in a 2-minute piece.
- [ ] Skin tones sit on the vectorscope skin line; whites neutral; shots in a scene match.
- [ ] Waveform: no clipped highlights on faces; blacks not crushed below 0.
- [ ] Dialogue intelligible on phone speakers; music under speech; integrated ≈ −14 LUFS, true peak ≤ −1 dBTP.
- [ ] Titles spelled exactly as the brief; legible at phone size; on screen long enough to read twice.
- [ ] Music licence covers the platform and use; credit text written.
- [ ] Export matches platform specs (YouTube: H.264 High, closed GOP, 4:2:0, BT.709, AAC 48 kHz, `+faststart`).

## Common mistakes
- **Cutting pictures before the story.** The edit wanders. Fix: paper edit and VO/music spine first.
- **Music too loud.** The most common client note ("music too loud and distracting"). Fix: duck 10–15 dB under speech, choose softer tracks, check on a phone.
- **Transition salad.** Wipes, spins and glitches cheapen it. Fix: cuts; one dissolve where time passes.
- **Big centred titles over the subject.** Fix: right-aligned, thin, smaller, placed in empty space.
- **Grading before correcting.** A look on mismatched shots makes it worse. Fix: correct and match first, then one gentle look.
- **Variable frame rate phone footage** drifts out of sync. Fix: transcode to constant frame rate (ProRes or high-bitrate H.264) before editing.
- **Endless rounds.** Fix: agree two review rounds and collect notes against timecodes.

## Verify before done
- Watch the final export start to end once at full screen and once on a phone (or scaled to 390 px wide) with sound.
- Show: export ffprobe (codec, size, fps, duration), loudness (`ebur128`), 4–6 stills (opening, each title, end card).
- Proofread every title against the brief, character by character.
- Step through each cut point for flash frames.

## Handover
- Final file(s), review file, project file plus a media-managed copy (consolidated media, proxies excluded).
- Music licence and credit line, font names/licences, a short `delivery_notes.md` (versions, settings, open items).

## Examples
- "Cut a 90-second promo from these event clips with calm music and our logo at the end." → hook-first 90 s edit, licensed calm track, right-side thin titles, end card, 1080p + 4K H.264.
- "Edit this 4-minute interview into a 2-minute story and add b-roll." → transcript-driven cut, J/L cuts, b-roll covering jump cuts, lower thirds, −14 LUFS mix.
- "Colour correct these three cameras so they match, then export for YouTube." → per-clip correction with scope stills, matched scene, YouTube-spec export.
- "Make a rough cut for review today, final next week." → timecoded review export + notes table, then fine cut.

## References
- `references/edit-craft.md`: pacing numbers, BPM/bar maths, cut rules, colour order, audio levels; read during steps 4–9.
- `references/sources.md`: sources and what is unverified.
- Related skills: `ffmpeg-finishing-master` (master/deliveries), `video-reels-shorts` (vertical cut-downs), `film-music-sfx` (music on the bar grid and SFX).
