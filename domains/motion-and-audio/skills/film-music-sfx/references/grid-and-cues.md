# Grid maths, retiming and cue design

## Frames and time
- Global frame `f` is 1-based. It plays at `t = (f − 1) / fps` seconds.
- `beat_frames = fps × 60 / BPM`; `bar_frames = 4 × beat_frames` (4/4).

| fps | BPM | beat (f) | bar (f) | 8 bars (s) |
|---|---|---|---|---|
| 30 | 120 | 15 | 60 | 16.0 |
| 30 | 100 | 18 | 72 | 19.2 |
| 30 | 90 | 20 | 80 | 21.3 |
| 25 | 125 | 12 | 48 | 15.4 |
| 24 | 120 | 12 | 48 | 16.0 |
| 24 | 96 | 15 | 60 | 20.0 |
| 60 | 120 | 30 | 120 | 16.0 |

BPMs that give whole-frame beats avoid drift. For others, compute each cue in seconds and round to the nearest frame; error ≤ ½ frame (17 ms at 30 fps) is inaudible.

## Finding BPM and the first downbeat
1. Stock page BPM is usually right; check it.
2. `aubio tempo music.wav` gives a global BPM; `aubio beat music.wav` gives beat times.
3. Python: `tempo, beats = librosa.beat.beat_track(y=y, sr=sr)`; half/double-time errors are common, so sanity-check by tapping along.
4. Find bar 1 beat 1 (`t0`) on the waveform (the first kick). If `t0 ≠ 0`, either trim the music head so the downbeat is at 0, or offset every cue by `t0 × fps`.

## Planning shots on the grid
- Cuts on bar lines; hero moments on the downbeat after a build (often bar 8 or 16 → "the drop").
- Shots of 2–4 bars. Shorter feels like a trailer, longer like a showcase. Calm brand films: 4 bars.
- Give each shot 8 handle frames each side when rendering, so cuts can slide by a beat.
- Fewer transitions: straight cuts on the bar, an occasional motivated move (parallax wipe, whip). The senior-reviewer note: simple, elegant, fewer transitions.

## Retiming to a new track
- Factor `k = old_BPM / new_BPM` (120 → 100: k = 1.2). Film length × k.
- Map frames: `new = (old − 1) × k + 1`. Keep the cue list in old frames and map in one place, or convert once and delete the old list. Never keep both live.
- For 3D: scale keyframes and handles, not the scene's frame mapping (frame mapping breaks image-sequence lookups).
- Simulations (fluids) are re-baked on the new timeline, not stretched.

## Shot list format (SHOTS.md)
```
# 90 s, 120 BPM grid (beat 15 f, bar 60 f). Global frames, 1-based. Cuts on bar lines.
| # | frames | bars | shot | on-beat actions | text |
| S01 | 1–240 | 0–4 | dark → light rises over horizon | glint on bar 4 downbeat | none |
| S03 | 481–720 | 8–12 | DROP: hero push + spin settle | impact 481, spin stops bar 10 | product name |
```
The "on-beat actions" column is the cue list's source.

## Cue design by event (2–4 layers each)
| Event | Layers | Duck |
|---|---|---|
| Bar-line cut | deep whoosh (body) + airy/space whoosh high-passed 200 Hz | 3–4 dB |
| Drop / hero hit | riser ending on the frame + swoosh-to-bass hit + impact + sub boom (−2…−4 dB rel) | 8–9 dB |
| Screen wakes / UI | soft power-up (HP 300, LP 9 k) + short digital tick | 2 dB |
| Mechanical turn | real metal click every 2 beats; ratchet on downbeats; low ticking bed | 2 dB |
| Parts explode / snap | radiant whoosh + metal workshop hit; snaps on 8th notes | 2–3 dB |
| Pulse / heartbeat | short low bass hit cropped 0.25–0.4 s, LP 220–300 Hz | 1–3 dB |
| Whip pan | deep whoosh + fast flyby | 5 dB |
| Water | real splash + water impact + cropped sub boom; droplets high-passed 1.5 kHz | 5 dB |
| Charge-up | machine power-up ending on the hit + riser | 0 |
| End card | one quiet click; let the music end itself | 0 |

Avoid: tonal chimes, bells, glass shimmers, harp glissandi (unless asked).

## Density
- ~15 SFX events per minute for an energetic product film; 6–10 for a calm one. Count events (frames), not layers.
