# Video editor cheat sheet

## Story and pace
- Paper edit first: `beat | message | shot | duration`. VO or music is the spine; pictures go on top.
- Hook in the first 2 s (vertical) or 5 s (16:9). No logo-only openings.
- Beat in frames = `fps * 60 / BPM` (30 fps: 120 BPM = 15 f, 100 BPM = 18 f). Cut big changes on bar lines; compute every marker from frame 1.
- Straight cuts by default. One motivated transition style per film at most.
- Trim 2–6 frames off heads and tails; cut on action; J/L cuts for dialogue.

## Look
- Order: correct (exposure, WB) → match → one gentle look → secondaries.
- Grade in 16-bit (`format=gbrp16le`). Proven gentle curve:
  `curves=all='0/0.012 0.04/0.058 0.15/0.175 0.4/0.425 0.75/0.765 0.92/0.925 1/0.975',colorbalance=bs=0.008:bm=0.004:rh=0.004`
- Scopes: no clipped faces on the waveform, skin on the vectorscope skin line.

## Titles and captions
- Right side, thin font (200–300), one title + one subtitle line, 0.4 s fades, end card holds ~5 s.
- Copy quoted from the official source, proofread character by character.
- Vertical safe box (1080x1920): keep text out of top 14 % (269 px), bottom 35 % (672 px), 6 % sides (65 px).
- Captions 2–4 words per cue; proofread names and numbers; never over the mouth.

## Sound
- Music under the voice (−10 to −15 dB) and under SFX (SFX +3 to +6 dB at hits). "Music too loud" is the top client note.
- ~15 SFX per minute; real sounds for real actions; no tonal chimes/bells/shimmers unless asked.
- Master ≈ −14 LUFS integrated, ≤ −1 dBTP. Measure: `ffmpeg -nostats -i f -af ebur128=peak=true -f null -`.

## Master and delivery
- Master: ProRes 422 HQ, `yuv422p10le`, BT.709 tagged, PCM 24-bit 48 kHz (`scripts/grade_master.sh`).
- Tag colour inside the graph: `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv`.
- YouTube: H.264 High, closed GOP = fps/2, 4:2:0, AAC 48 kHz, `+faststart`; 4K SDR 35–45 Mbps (`scripts/deliverables.sh yt4k`).
- Apple HEVC: `-tag:v hvc1`. Speed variant: `setpts=PTS/s` + `atempo=s`.
- Encode every delivery from the master, never from another delivery.
- Shorts: square/vertical up to 3 min. Reels ads: 9:16, 1440x2560 recommended, ≤ 4 GB.

## Safety
- Premiere via MCP: never save, save-as, remove or delete without an explicit request. Captions go on an empty track.
- Ask before overwriting files (`FORCE=1` only after a yes). Keep the master forever.

## Done means
- ffprobe of every file, loudness report, stills at each title and the end card, full watch in VLC with headphones and once on a phone.
