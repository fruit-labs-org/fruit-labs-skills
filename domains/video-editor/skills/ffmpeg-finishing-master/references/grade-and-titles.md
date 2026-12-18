# Grade and titles

## The default grade (16-bit)
```
format=gbrp16le,
curves=all='0/0.012 0.04/0.058 0.15/0.175 0.4/0.425 0.75/0.765 0.92/0.925 1/0.975',
colorbalance=bs=0.008:bm=0.004:rh=0.004
```
- Black point lifted to 0.012: a soft, filmic floor that survives platform re-encodes without crushing.
- Mids lifted 0.025: a little air without looking flat.
- White point 0.975: highlights roll off instead of clipping.
- Shadows slightly cool, highlights a touch warm: a clean "premium product" feel.
- It is deliberately gentle. The senior-reviewer direction for this kind of work: simple and elegant, like Apple ads. Let the picture breathe; no heavy teal-orange, no crushed blacks.

## Other looks
- **Client LUT:** `GRADE="lut3d=file=/path/to/look.cube:interp=tetrahedral"`. Check the LUT's expected input (Rec.709 vs log). A log LUT on Rec.709 footage looks burnt.
- **Exposure / contrast nudge:** `eq=contrast=1.03:brightness=0.01:saturation=1.02` (after `format=gbrp16le`).
- **Match two cameras:** grade each clip in the NLE first; this script is for a single final pass.
- Always compare before/after stills side by side: `ffmpeg -i a.png -i b.png -filter_complex hstack cmp.png`.

## Titles as PNG overlays
- Write each title as HTML/CSS (web font, weight 200–300, letter-spacing), render with headless Chrome to a transparent PNG at the master size. Pass the window size literally or from an array; in zsh a string variable isn't word-split and gives tiny images.
- **Layout that reviewers approved:** right side of frame, thin font, one title line + one subtitle line, generous margins (inside 90 % action-safe), never on the subject.
- **Timing:** start on a cut or a beat, 0.4 s fade in and out, hold at least 2 s per 5 words; end card fades in (0.6 s) and holds about 5 s.
- **Fewer is better:** one idea per title. Don't animate letters; a fade is enough.
- Check a still at each title's midpoint at 100 % and at phone size (scale to 390 px wide).
