# Motion system (defaults at 30 fps)

## Durations
| Action | Frames | Seconds |
|---|---|---|
| Small UI element in/out | 8–12 | 0.27–0.4 |
| Text line in | 12–18 | 0.4–0.6 |
| Scene transition | 12–20 | 0.4–0.67 |
| Hold for reading a short line | ≥ 60 | ≥ 2 |
| Logo resolve | 30–45 | 1–1.5 |
Title fades in the proven film edits: 0.4 s in, 0.4 s out; end card held ~5 s.

## Easing
- Entrances: ease-out (fast start, soft landing), e.g. cubic-bezier(0.16, 1, 0.3, 1).
- Exits: ease-in, shorter than the entrance.
- Moves across the frame: ease-in-out.
- Overlap related actions by 2–4 frames (follow-through); stagger lists by 2–3 frames per item.

## Type
- One family, 2 weights. Headlines medium/bold; secondary lines thin (200–300).
- 1080p minimums: body ≥ 36 px, captions ≥ 42 px on 9:16.
- Calm title layout (senior-reviewer preference): right-aligned, thin, one line + one subline, lots of space.

## Transitions
- Default: straight cut on a music bar.
- One "signature" move for the whole piece (push, match-cut, or mask wipe), used sparingly.
- No spins, page curls, glitch packs, light-leak overlays unless the brand demands it.

## Colour and contrast
- Brand primary + neutral background + one accent for emphasis.
- Contrast ≥ 4.5:1 for text (WCAG 2.2 AA, 1.4.3).
- No more than three flashes per second; avoid saturated red flashes (WCAG 2.3.1).

## Safe zones
- 16:9: keep text inside the central 90 % (title-safe).
- 9:16 reels/shorts: keep text out of the top ~14 % and bottom ~20 % (platform UI), and the right ~12 % (buttons).
- 1:1: central 90 %.

## Sound
- Music soft and under; duck −6 dB under VO.
- SFX: soft UI ticks, airy whooshes on major moves; no tonal chimes or bells unless asked.
