# Motion and audio cheatsheet

## Style (from senior-reviewer feedback)
- Simple and elegant, like a premium product ad. One idea per frame.
- Fewer transitions: straight cuts on the bar; one signature move at most.
- Soft music, always under the SFX and the voice.
- Titles on the right, thin font, one line + one subline; fades 0.4 s in/out.
- No tonal chime, bell or shimmer SFX unless asked.

## Music grid
- Frame f (1-based) plays at `(f − 1) / fps` s.
- `beat = fps × 60 / BPM` frames; `bar = 4 × beat`. 30 fps: 120 BPM → 15/60 f; 100 BPM → 18/72 f.
- Retime picture to music: `k = old_BPM / new_BPM`; `new_frame = (old − 1) × k + 1`.
- Align each SFX's loudest moment to the frame, not its start.
- ~15 SFX events per minute for an energetic film, 6–10 for a calm one.
- Duck music 3–4 dB on cuts, 8–9 dB on the hero hit, 6 dB under voice.

## Loudness (measure: `ffmpeg -nostats -i f.wav -af ebur128=peak=true -f null -`)
| Delivery | Integrated | True peak |
|---|---|---|
| YouTube / social | −14 LUFS | ≤ −1 dBTP |
| Apple Podcasts | −16 LKFS ±1 | ≤ −1 dBFS |
| Broadcast EBU R128 | −23 LUFS | ≤ −1 dBTP |
- Normalise the WAV first, then encode, then re-measure.
- Two-pass loudnorm with measured values (`podcast-audio-edit/scripts/loudnorm_2pass.sh`).
- Masters: 48 kHz 24-bit PCM; stems 32-bit float.

## Voiceover
- One voice, no auditions, one full-script generation; fix single sentences only.
- Never resend a pending TTS request as a retry.
- ~145 words per minute calm; words per shot ≈ (seconds − 1) × 2.4.
- Verify with a transcript diff against the approved script.

## Subtitles (Netflix English defaults)
- 42 chars/line, 2 lines, 20 CPS adult (17 kids).
- 5/6 s to 7 s per subtitle; 2-frame minimum gap; close gaps < 0.5 s.
- Snap in/out to shot changes within 0.5 s; never 1–11 frames off a cut.
- Check: `python3 subtitles-translation/scripts/subcheck.py subs.srt --fps 25`.
- Burn-in needs ffmpeg with libass; else overlay HTML-rendered PNGs.

## Thumbnails and stills
- 16:9, ≥ 1280x720 (YouTube recommends 3840x2160); JPEG < 2 MB to be safe.
- ≤ 3 words; readable at 320 px; contrast ≥ 4.5:1; bottom-right badge zone empty.
- Render: `render_html_png.sh page.html out.png 1920 1080 --preview` (args as an array; zsh won't split a string).

## Motion
- Ease-out entrances, ease-in exits, overlap 2–4 frames.
- Text ≥ 2 s on screen; ≤ 3 flashes per second (WCAG 2.3.1).
- Re-compose 9:16 and 1:1; never just crop 16:9.
- Logo intro: 3 s (2 motion + 1 hold), sting 1.5 s; final frame identical to the logo.
- Alpha: ProRes 4444 (`-profile:v 4 -pix_fmt yuva444p10le`); master ProRes 422 HQ (`-profile:v 3`).

## Always
- Get approval at each gate before spending credits or render time.
- Credit music with the exact artist and track; licences on file.
- Never post or send anything without the user's explicit request.
