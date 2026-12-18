# Mixing: ducking, levels, loudness

## The mixer's algorithm (scripts/sfx_mix.py)
1. Load music (stereo, 48 kHz), trim/pad to the film length, normalise its peak to −1 dBFS.
2. Load each SFX, peak-normalise, find its loudest 10 ms (RMS) unless `peak_s` is given.
3. **Duck envelope** per cue with `duck_db > 0`: 15 ms ramp in, 120 ms hold, 350 ms release; overlapping ducks take the max. Optional VO ducking: −6 dB while voice is above −40 dBFS, 50 ms attack, 400 ms release, 300 ms hold.
4. Apply the duck to the music.
5. For each cue frame, sum its layers (each at `rel_db`) aligned so their peaks hit the frame. Measure the cue's peak in its attack window (−0.1 s … +0.4 s) and the ducked music's peak in the same window (with a floor 14 dB under the music max, so quiet intros don't break it). Scale the cue so it sits `target[group]` dB over the music.
6. Sum music + SFX (+ VO), fade the music in 0.3 s, fade SFX out over the last 0.5 s.
7. Loudness: measure with `ebur128`, apply make-up gain and a limiter (`alimiter`, 4× oversampled), iterate up to 4 times until within 0.15 LU of target.
8. Write the mix (24-bit), stems (float, pre-limiter at master gain) and the cue sheet.

## Default targets (dB over the local ducked music peak)
| group | dB | why |
|---|---|---|
| hit | +6 | the drop and final hit must land |
| whoosh / snap / click | +4 | clearly audible on laptop speakers |
| riser | +3 | builds, then the hit takes over |
| ui | +2 | detail, not punctuation |
| pulse | −1 | felt rhythm under the music |
| bed | −3 | texture only |
Reviewer feedback that set these: "SFX clearly audible, 3–5 dB over the music at hits" and "music too loud and distracting".

## Loudness targets
| Delivery | Integrated | True peak |
|---|---|---|
| YouTube / social (normalise to about −14) | −14 LUFS | ≤ −1 dBTP |
| Punchy film master (proven) | −13 LUFS | limiter ceiling ~−1.7 dBFS |
| Podcast (Apple) | −16 LUFS ±1 | ≤ −1 dBTP |
| Broadcast EBU R128 | −23 LUFS | ≤ −1 dBTP |
YouTube turns loud uploads down but does not turn quiet ones up, so don't deliver much below −14.

Measure: `ffmpeg -nostats -i mix.wav -af ebur128=peak=true -f null -` (read `I:` and `Peak:` in the summary).

## EQ habits
- High-pass airy whooshes at ~200 Hz so they don't muddy the sub.
- Low-pass beds/swells at 900–2500 Hz so they sit behind.
- Lower an SFX's pitch (play at 0.8–0.9 rate) to make it heavier.
- Crop long tails (keep 0.25–2.5 s) with a 20 ms fade.

## Music choice
- Soft, minimal, a clear pulse, an obvious drop or lift for the hero moment, a natural ending ("stinger" end) so the film can end on it.
- Audition candidates against a click-track stand-in at the same BPM before buying/committing.
- Prefer instrumental under VO.
