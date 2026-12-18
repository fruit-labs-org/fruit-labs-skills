---
name: film-music-sfx
description: Scores and sound-designs a short film, product film, ad or animation, frame-accurately. Analyses the music BPM, cuts the picture on the bar grid (beat = fps*60/BPM frames), places SFX from a shot list at exact frames, ducks the music under hits and voice (sidechain), keeps music under the SFX, masters loudness, and delivers a mix, stems and a cue sheet. Use when the user asks for music and SFX, sound design, "add sound effects", "sync the edit to the beat", a cue sheet, audio mix for a film, stems, or says the music is too loud.
license: MIT
metadata:
  author: Fruit Labs
  domain: motion-and-audio
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Film music and SFX

You get a soundtrack that is locked to the picture: cuts land on bar lines, every SFX lands on its exact frame, the music ducks out of the way of hits and voice, and the final mix meets a loudness target. The method was proven on real 60–110 s 4K product films (about 15 SFX per minute, 120 and 100 BPM grids, a film retimed ×1.2 to fit the chosen track). Deliverables are a 24-bit 48 kHz mix, 32-bit float stems and a cue sheet CSV that anyone can audit.

## Intake

1. **Music source and licence?** Default: a licensed stock track the user already owns, with the exact artist and title for the credit. Never use unlicensed music.
2. **Feel?** Default: soft, minimal, elegant (Apple-ad style). The recurring client note was "music too loud and distracting", so the default is music sitting under the SFX.
3. **Film length and fps?** Default: read from the edit (`ffprobe`), 30 fps.
4. **SFX library?** Default: the user's licensed library; list files by category (whoosh, impact, sub boom, riser, click, UI, water, foley).
5. **Voiceover?** Default: none. If yes, the music ducks −6 dB under the voice.
6. **Platform loudness?** Default: −14 LUFS integrated, true peak ≤ −1 dBTP for web/social; −13 LUFS for a punchier film master was used on proven jobs. Broadcast needs its own spec (EBU R128 −23 LUFS).
7. **Tonal chimes, bells, shimmers?** Default: **no**, unless the user asks. They read as cheap and fight the music's key.

## Output levels

- **quick:** music bed trimmed to length with a fade, 3–6 key SFX (cut whooshes, one hit), loudness-normalised.
- **standard (default):** full cue list from the shot list (~15 SFX/min), ducking, master at the target, stems, cue sheet.
- **detailed:** standard plus 2–3 music candidates auditioned on a click-track stand-in, a retime plan if the BPM doesn't fit, and a VO hook.
- **expert:** detailed plus per-group target levels tuned against reviewer notes, alternate mixes (music −2 dB, SFX −2 dB), and speed-variant conform.
- **Audience:** `beginner` explains bars, ducking and LUFS; `pro` gives files and the cue sheet; `client-ready` adds a one-page sound brief and music credit.

## Workflow

1. **Read the BPM.** Use the stock page's BPM if listed, then confirm by ear or tool (`aubio tempo music.wav`, or `librosa.beat.beat_track` in Python). Confirm on the waveform that the first downbeat is where you think (find `t0`, the time of bar 1 beat 1).
2. **Build the grid.** `beat_frames = fps * 60 / BPM`, `bar_frames = beat_frames * 4` (4/4). Examples: 30 fps @ 120 BPM → beat 15 f, bar 60 f; @ 100 BPM → beat 18 f, bar 72 f. A frame is on the grid when `(frame − 1 − t0*fps) % beat_frames == 0`. Prefer BPMs that give whole frames; otherwise round each cue to the nearest frame and accept ±½ frame.
3. **Fit the film to the music, not the music to the film.** If the edit was planned on a different BPM, retime the picture by `old_BPM / new_BPM` (×1.2 for 120 → 100) and map cues with `new = (old − 1) × k + 1`. Time-stretching music by more than ~3 % is audible.
4. **Shot list → cue list.** From `SHOTS.md` (global frames, 1-based), write `cues.csv` (see `examples/cues.csv`):
   `frame,file,group,rel_db,duck_db,peak_s`. Layer 2–4 files per cue (body + top + sub). Typical design:
   - every bar-line cut: deep whoosh + airy whoosh, duck 3–4 dB
   - the drop / hero moment: riser into swoosh-to-bass-hit + impact + sub boom, duck 8–9 dB
   - mechanical moves: real metal clicks on beats; UI changes: short digital ticks
   - water: real splash + low impact, never a synth fake
   - end card: one soft click, then let the music finish
5. **Peak alignment.** A whoosh peaks late; place its *loudest moment* on the frame, not its start. Leave `peak_s` blank to auto-detect the loudest 10 ms, or set it (e.g. a riser that should peak 2 s after its start).
6. **Mix:**
   `python3 scripts/sfx_mix.py --music music.wav --cues cues.csv --sfx-dir sfx/ --fps 30 --out out/ --lufs -14`
   Add `--duration 108` to force length, `--vo vo.wav` for voice ducking, `--tgt hit=5 --tgt whoosh=3` to tune. Each cue is scaled so its peak sits a set number of dB above the *ducked* music around it (defaults: hit 6, whoosh 4, riser 3, ui 2, pulse −1, bed −3, other 3). The script prints sfx-over-music dB per cue. Run `--dry-run` first to validate the cue list without writing; see `--help` for `--tp`, `--grid BPM`, `--allow-tonal` and `--force` (it won't overwrite an existing mix without it).
7. **Listen** on headphones and on laptop speakers, at the cue sheet's key frames. Adjust `rel_db`, `--tgt`, or swap files; rerun (it is deterministic).
8. **Lay back** to the picture: `ffmpeg -i film.mov -i out/mix.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s24le review.mov` and watch in VLC frame by frame around the hits.
9. **Credits:** record the music's exact artist and track name for the description.

## Quality bar

- [ ] Every cut lands on a bar line (or a deliberate beat); checked on the cue sheet's frame numbers.
- [ ] Every SFX peak is within ±1 frame of its picture event (step through in a player).
- [ ] Music sits under SFX: hits +4 to +6 dB over the local ducked music peak (script report).
- [ ] No tonal chime, bell or shimmer SFX unless requested.
- [ ] Density about 15 SFX per minute (count cue sheet rows ÷ minutes); fewer is fine for a calm film.
- [ ] Integrated loudness within ±0.5 LU of target; true peak ≤ −1 dBTP (`ffmpeg -i out/mix.wav -af ebur128=peak=true -f null -`).
- [ ] 48 kHz 24-bit PCM master; stems in 32-bit float so pre-limiter peaks don't clip.
- [ ] Music licence and credit text recorded.
- [ ] Music ends naturally on the end card (no hard cut, no fade in the middle of a phrase).

## Common mistakes

- **Music too loud.** The most frequent reviewer note. Default to music under the SFX and soft overall; duck under every hit.
- **SFX early or late by 3–6 frames.** Cause: aligning the file start, not its peak. Fix: peak alignment (`peak_s`).
- **Retiming with Blender's frame_map.** It also remaps image-sequence lookups and screens break. Scale keyframes instead (see the 3d-artist film skill) and recompute the cue frames.
- **Cue list in old frames after a retime.** Map every cue with `new = (old − 1) × k + 1` and keep one source of truth.
- **Too many layers.** Six stacked whooshes smear. 2–3 layers per cue, high-pass the top layer (~200 Hz), low-pass beds (~900 Hz).
- **Referencing near-silence.** In a quiet intro the "music peak" is tiny, so SFX get scaled to nothing or explode. The script uses a floor (−14 dB below the music max).
- **Clipped stems.** Writing stems as 24-bit after make-up gain clips. Write float.
- **Chimes for "premium".** Tonal shimmer sounds cheap and clashes with the key. Use texture (air, metal, sub) instead.

## Verify before done

1. Show the script's report: LUFS, true peak, and sfx-over-music dB for each key cue.
2. `ffprobe out/mix.wav` → 48000 Hz, 2 ch, s32 (24-bit), duration equals the film ±1 frame.
3. Spot-check 3 hits: export the 1 s around each with picture and confirm sync by stepping frames.
4. Count SFX per minute from `out/cue_sheet.csv`.
5. Confirm with the user before replacing any previous mix (the script writes into `--out`; use a new folder per version).

## Handover

- `mix.wav` (24-bit 48 kHz), `stems/music.wav`, `stems/sfx.wav`, `stems/sfx_<group>.wav`, `stems/vo.wav` (float).
- `cue_sheet.csv` (frame, time, group, file, gain, duck).
- `cues.csv` + shot list (editable source), music credit line, licence notes.

## Examples

1. "Add music and sound effects to this 90 s product film; here is the shot list." → BPM grid, cue list, mix at −14 LUFS, stems, cue sheet.
2. "The music is too loud and the whooshes are late." → peak-aligned cues, music −3 dB under hits, new report showing +4–6 dB SFX over music.
3. "Retime my 120 BPM edit to this 100 BPM track." → ×1.2 retime plan, mapped cue frames, new mix.
4. "Score this 30 s reel softly, no chimes, with my voiceover." → soft bed, 6–8 cues, voice ducking −6 dB, −14 LUFS.

## References

- `references/grid-and-cues.md`: BPM grid maths, retime maths, shot list format, cue design per event type. Read before writing cues.
- `references/mixing.md`: ducking shapes, level targets, loudness, the mixer algorithm. Read when tuning the mix.
- `references/sources.md`: URLs.
- `scripts/sfx_mix.py`: the mixer (numpy + soundfile; ffmpeg for loudness).
- `examples/cues.csv`, `examples/SHOTS.md`: a worked 90 s cue list and shot list.
