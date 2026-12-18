# Grade and sound design detail

## Grade node plan (Resolve-style, works in any NLE as layers)
1. Input transform (log → Rec.709 or ACES IDT) if footage is log.
2. Exposure / white balance (primary).
3. Contrast curve (gentle S, pivot at mid-grey).
4. Shot match (only what differs from the hero shot).
5. Secondary: skin / sky / product colour (qualifier + soft key).
6. Look (shared across the timeline): slight cool shadows, neutral mids, warm-neutral highlights.
7. Output: Rec.709 gamma 2.4, legal range; soft clip.

A proven "premium product" look in ffmpeg (16-bit):
`curves=all='0/0.012 0.04/0.058 0.15/0.175 0.4/0.425 0.75/0.765 0.92/0.925 1/0.975',colorbalance=bs=0.008:bm=0.004:rh=0.004`

## Shot list format (`docs/SHOTS.md`)
`| # | frames (global, 1-based) | bars | shot | on-beat actions | text |`
- Header line: length, fps, BPM, beat and bar in frames.
- Add 8 handle frames each side when rendering CG shots.
- Mark transition types per cut (e.g. `PX` = parallax foreground wipe: a foreground element crosses the lens in the last 6 + first 6 frames, camera keeps moving the same direction).

## Retiming to a new tempo
- factor = old BPM / new BPM (e.g. 120 → 100: ×1.2). new_frame = (old_frame − 1) × factor + 1.
- Scale animation keyframes and their handles; don't use frame remapping on scenes that look up image sequences.
- Re-derive every cue frame from the formula; write both old and new frames in the shot list.

## SFX layering per event (one "cue" = all layers on one frame)
| Event | Layers | Duck music |
|---|---|---|
| Cut on a camera move | deep whoosh body + airy whoosh on top (high-passed 200 Hz) | 4 dB |
| Drop / reveal | riser into it, swoosh-to-bass hit, impact, 1–2 sub booms | 8–9 dB |
| Mechanical action | real metal clicks / ratchets, every 2 beats | 2–3 dB |
| Screen / UI wake | soft power-up swell + short digital texture | 2 dB |
| Water | real splash + low impact + droplet ticks after | 5 dB |
| End card | one tiny tick or nothing | 0 |

- Place each SFX so its loudest 10 ms lands on the frame (not its file start).
- Balance layers inside a cue (rel dB), then scale the cue so it sits a set dB over the ducked music: hits +6, whooshes +4, risers +3, UI +2, pulses −1, beds −3.
- Duck envelope: 15 ms attack, 120 ms hold, 350 ms release.
- Budget: ~15 SFX per minute. Silence is a tool.
- No tonal chimes, bells or shimmer unless the user asks.

## Loudness
- Master −14 LUFS integrated (YouTube/streaming reference), ≤ −1 dBTP, 4× oversampled limiter.
- Measure: `ffmpeg -nostats -i mix.wav -af ebur128=peak=true -f null -`.
- Stems as 32-bit float at master gain so hits above 0 dBFS pre-limiter don't clip.
