---
name: ffmpeg-finishing-master
description: Finishes and masters a video with ffmpeg from the command line. It grades in 16-bit, overlays timed title PNGs with fades, lays in the final audio mix, writes a ProRes 422 HQ master with BT.709 tags, then makes H.264 and HEVC delivery files and speed variants. Use when the user asks to "export the final", "make the master", "ProRes master", "render for YouTube/Instagram", "make a 1.1x version", "encode for delivery", "colour grade with ffmpeg", or wants to finish a frame sequence or a locked edit without an NLE.
license: MIT
metadata:
  author: Fruit Labs
  domain: video-editor
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# ffmpeg finishing and mastering

You get one archival master (ProRes 422 HQ, 10-bit 4:2:2, BT.709, PCM 24-bit 48 kHz) and the delivery files cut from it: H.264 for YouTube and social, HEVC for Apple devices, and re-timed variants. The grade is done in 16-bit so gradients don't band. Every file is probed and looked at before it is called done. This is the finishing path used on real 90–110 s 4K product films.

## Intake
1. **Source:** a PNG/EXR frame sequence or a locked edit file? Default: whatever exists; prefer the 16-bit sequence over a re-encoded file.
2. **Frame rate:** default = the source rate (never convert 24↔30 at the end; re-time in the edit instead).
3. **Look:** default = the gentle print-like curve in `scripts/grade_master.sh` (lifted blacks, soft highlight roll-off, slightly cool shadows). Ask only if the user has a LUT or reference.
4. **Titles:** PNGs (with alpha) and their frame ranges? Default: none; if the film has titles, render them as HTML → PNG (right-aligned, thin font) and pass a `titles.txt`.
5. **Deliverables:** default = master + `yt4k` + `h264_1080`. Add `hevc4k`, `vertical`, `speed=<x>` only on request.
6. **Speed variant:** does the music need to stay on the beat? Default: re-time video and audio together (`atempo`), which keeps sync but shifts pitch-free tempo; if the SFX must hit new frames, re-run the mix instead.

## Output levels
- **quick:** H.264 1080p straight from the edit, no grade, `HW=1` (VideoToolbox) draft.
- **standard (default):** 16-bit grade, titles, ProRes 422 HQ master, H.264 2160p + 1080p, probe report, 3 checked frames.
- **detailed:** standard + HEVC 10-bit, speed variant(s), loudness report, frame-count check against the edit.
- **expert:** detailed + LUT/reference matching, waveform/vectorscope stills, checksum manifest, archive copy verified.
- **Audience:** `beginner` = explain each file and where to upload it; `pro` = commands + probe output only; `client-ready` = file list with sizes, durations and a one-line "what each file is for".

## Workflow
1. **Check the source.**
   - Sequence: count = film length in frames, no gaps, no tiny files: `ls seq | wc -l`, `find seq -name '*.png' -size -1M`.
   - File: `ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,color_primaries:format=duration -of default=nw=1 edit.mov`.
2. **Check the build.** `ffmpeg -hide_banner -encoders | grep -E 'prores_ks|libx264|libx265|videotoolbox'`. Some builds lack `drawtext`/`subtitles` (libass); burn titles and captions as PNG overlays instead, which this method already does.
3. **Write `titles.txt`** (see `examples/titles.txt`): `<png> <start frame> <end frame> [fade-in s] [hold]`. Frames are 1-based. 0.4 s fades; the end card gets `0.6 hold` (fade in, no fade out). One title + one subtitle line at most per card.
4. **Make the master:**
   `FPS=30 SIZE=3840x2160 scripts/grade_master.sh seq/ titles.txt final_mix.wav out/<Film>_4K_ProRes.mov`
   - `GRADE=none` for an already graded edit; `GRADE="lut3d=file=look.cube"` for a supplied LUT.
   - `DRY_RUN=1` prints the full ffmpeg command first; `FORCE=1` is needed to overwrite.
   - It ends with an ffprobe report: codec `prores`, profile `HQ`, `yuv422p10le`, `bt709`.
5. **Make deliverables** (the master is never modified):
   `scripts/deliverables.sh out/<Film>_4K_ProRes.mov out/delivery yt4k h264_1080 [hevc4k] [vertical] [speed=1.13]`
   - H.264: libx264 `-preset slow -crf 16`, High profile, closed GOP of half the frame rate, 4:2:0, BT.709 tags, AAC 320k 48 kHz, `+faststart` (YouTube's recommended upload shape).
   - HEVC: libx265 CRF 18 10-bit, `-tag:v hvc1` so Apple players open it.
   - `HW=1` swaps in VideoToolbox for fast drafts; use software encoders for finals.
6. **Loudness check** of the master: `ffmpeg -nostats -i master.mov -af ebur128=peak=true -f null - 2>&1 | tail -12`. Target the platform (≈ −14 LUFS integrated, ≤ −1 dBTP for YouTube/streaming). Fix in the mix, not here.
7. **Look at it.** Export stills at a title-in, mid-title and the end card, and one from every graded scene: `ffmpeg -ss 12.5 -i master.mov -frames:v 1 check_12.5.png`. Play the master and one delivery file in VLC from start to end.
8. **Hand over** (see Handover).

## Quality bar
- [ ] Master is ProRes 422 HQ (`apch`), `yuv422p10le`, BT.709 primaries/transfer/matrix tagged, PCM 24-bit 48 kHz.
- [ ] Frame count and duration match the edit exactly (±0 frames).
- [ ] Grade done at 16-bit (`gbrp16le`); no visible banding in skies/gradients on a 100% still.
- [ ] Titles fade 0.4 s in/out, end card fades in and holds; titles never cover the subject; within the 90% action-safe area.
- [ ] H.264 deliveries: High profile, 4:2:0, closed GOP, `+faststart`, BT.709, AAC 48 kHz (YouTube recommended upload settings).
- [ ] 2160p H.264 bitrate in YouTube's 35–45 Mbps SDR band or higher at CRF 16 (check `bit_rate` in the probe).
- [ ] HEVC carries `hvc1` tag and opens in QuickTime/Photos.
- [ ] Integrated loudness and true peak measured and within the target.
- [ ] Speed variant duration = master duration / factor (±1 frame) and audio stays in sync.

## Common mistakes
- **Untagged colour.** Filters drop colour metadata, the file plays washed out or too contrasty on Apple players. Fix: `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv` at the end of the graph plus `-color_*` output flags (both scripts do it). Verify with ffprobe.
- **8-bit grade.** Curves on 8-bit frames band in dark gradients. Fix: `format=gbrp16le` before any colour filter.
- **zsh word splitting.** A command stored in a string variable isn't split in zsh; build arrays (as the scripts do) or run under `bash`.
- **Overlay ends the stream.** A looped title PNG without `eof_action=pass` and a duration can freeze or cut the film. Fix: `-loop 1 -t <dur>` per title + `eof_action=pass`.
- **Re-encoding from a delivery file.** Each H.264 generation loses detail. Always encode deliveries from the master.
- **Audio drift on speed variants.** Changing only `setpts` leaves the audio long. Use `atempo` (0.5–2.0 per stage) together with `setpts`, or rebuild the mix at the new length if SFX must hit frames.
- **Forgetting `+faststart`.** Uploads and web players must read the whole file before playing.
- **Wrong scaling filter.** Default bicubic softens upscales; use `flags=lanczos`.
- **SMB reads of 16-bit 4K PNGs are slow** (about 1 fps). Copy the sequence local first.

## Verify before done
Show:
1. `ffprobe` of the master and every delivery (codec, profile, size, pix_fmt, colour tags, duration, bitrate).
2. The ebur128 summary (I, LRA, true peak).
3. At least 3 stills (title in, mid, end card) — open them and say what you see.
4. For speed variants: expected vs measured duration.

## Handover
- `<Film>_4K_ProRes.mov` (master, keep forever), `<Film>_2160p_h264.mp4` (YouTube), `<Film>_1080p_h264.mp4` (social/review), optional `_2160p_hevc.mp4`, `_x<speed>.mov`.
- `titles.txt`, the grade string or LUT, the exact commands (copy the `DRY_RUN=1` output into `delivery_notes.md`).
- Probe + loudness report, and a note of anything not done (for example "no captions burned in").

## Examples
- "Export the final: the frames are in edit/seq, titles in titles/, mix is final_mix.wav, 30 fps." → ProRes 422 HQ 4K master + YouTube and 1080p H.264, probe report, three stills.
- "Make a 1.13x faster version of the master for Instagram." → `speed=1.13` ProRes, then `h264_1080` from it; durations reported.
- "Give me an HEVC copy that plays on iPhone." → `hevc4k` with `hvc1` tag, verified in the probe.
- "Grade this edit with my LUT and add the end card for the last 5 seconds." → `GRADE="lut3d=file=look.cube"`, end card with `hold`, master + deliveries.

## References
- `references/encoding-specs.md`: codec/bitrate/tag tables for master and platforms; read when choosing delivery settings.
- `references/grade-and-titles.md`: the grade curve explained, LUT use, title PNG workflow; read before changing the look or titles.
- `references/sources.md`: official docs used.
- `scripts/grade_master.sh`, `scripts/deliverables.sh`, `examples/titles.txt`.
