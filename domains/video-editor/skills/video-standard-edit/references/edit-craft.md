# Edit craft numbers

## Music grid
- Beat length in frames = `fps * 60 / BPM`. At 30 fps: 120 BPM → 15 f, 100 BPM → 18 f, 90 BPM → 20 f. Bar (4/4) = 4 beats.
- Find BPM: the track's metadata or store page first; otherwise tap along for 8 bars, or detect onsets in a DAW. Confirm by placing markers every bar and checking the last one still lands on the downbeat.
- Cut on bar lines for big changes, on beats for fast montage. Cutting every beat feels frantic; every bar or every 2 bars feels premium.
- Never accumulate rounding: compute each marker from frame 1 (`round(1 + n * beat)`).

## Pacing (typical, adjust by eye)
| Piece | Average shot |
|---|---|
| Energetic promo / montage | 1–2 s |
| Product / brand film (premium) | 2.5–4 s |
| Explainer with VO | 4–8 s |
| Interview / testimonial | as long as the thought; cover cuts with b-roll |

## Cut rules
- Cut on action (the movement starts in shot A, completes in shot B).
- 30-degree and shot-size rule: change angle ≥ 30° or size by at least one step, or it reads as a jump cut.
- Keep screen direction across cuts; keep eyelines consistent in dialogue.
- J-cut: next shot's audio starts before its picture. L-cut: the picture changes while the previous audio continues. Use them to smooth dialogue.
- Trim 2–6 frames off heads/tails; most beginner cuts are late.
- Hold the end card ~5 s; the last image is what people remember.

## Colour order
1. Exposure and white balance (primary correction), per clip.
2. Shot matching inside the scene.
3. One look for the whole piece (gentle).
4. Secondaries (skin, sky) only if needed.
5. Check on scopes: waveform (no clipped faces), vectorscope (skin line), parade (neutral whites).

## Audio levels (starting points)
- Dialogue peaks around −6 to −10 dBFS before the final loudness pass.
- Music under speech: −10 to −15 dB relative; in gaps: let it come up gently (fades ≥ 0.5 s).
- High-pass dialogue at 80 Hz; de-ess around 5–8 kHz if harsh.
- Final: ≈ −14 LUFS integrated, ≤ −1 dBTP for YouTube/social; leave dynamic range for films.

## Titles
- Thin font (weight 200–300), right side, tracking +2–5 %, white or brand colour with a soft shadow only if needed.
- Size: title ≈ 4–5 % of frame height, subtitle ≈ 2.5–3 %.
- Safe area: inside 90 % (action safe) of the frame; for vertical see `video-reels-shorts`.
