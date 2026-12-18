# Edit, titles, audio and master

## Frame sequence
- Symlink every shot's frames into one global sequence `edit/seq/000001.png …`, taking the latest render folder per shot. Then check:
  - the count equals the film length
  - no files are missing
  - no file is under 1 MB

## Titles
- Write each title as an HTML/CSS page (web fonts, gradients, letter-spacing). Render it with headless Chrome to a transparent 3840x2160 PNG (`scripts/render_title.sh`).
- **Layout:**
  - keep titles away from the product
  - the senior-reviewer note: right-aligned titles in a thin font read better than big centred ones
  - one line of title plus one line of subtitle at most
- **Timing:** a fade-in and fade-out of 0.4 s each. Hold the end card about 5 s.

## Grade (16-bit)
`format=gbrp16le, curves=all='0/0.012 0.04/0.058 0.15/0.175 0.4/0.425 0.75/0.765 0.92/0.925 1/0.975', colorbalance=bs=0.008:bm=0.004:rh=0.004`
This is a gentle lift of the blacks, a soft roll-off of the highlights, and slightly cool shadows.

## Master
- ProRes 422 HQ, `yuv422p10le`, BT.709 tags, PCM 24-bit 48 kHz. That's about 4 GB per 108 s at 4K.
- **Speed variant (`1.13x`):** `setpts=PTS/1.13` with `atempo=1.13`. Re-time the SFX instead if they must stay on the beat.
- Play it in VLC for review.

## Audio
- Licensed stock music (Motion Array or similar). Read the BPM, and cut the film to the bar grid.
- A Python mixer (numpy + soundfile) places the SFX at frame-accurate times from `SHOTS.md`, with sidechain ducking under hits. It writes stems plus a cue sheet CSV.
- **SFX rules:**
  - whooshes on camera moves, impacts on landings, a sub boom on the drop, real water for splashes
  - no tonal chimes or bells
  - about 15 SFX per minute is plenty
- **Loudness:** keep the music under the SFX. A frequent piece of feedback was "music too loud and distracting".
