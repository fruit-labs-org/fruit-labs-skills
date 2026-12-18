---
name: subtitles-translation
description: Creates, times, translates and checks subtitles and captions (SRT and WebVTT) for films, ads, reels, YouTube videos and podcasts. Transcribes speech, segments lines by sense, applies professional timing rules (42 characters per line, 2 lines, 20 characters per second, 5/6 s to 7 s per subtitle, 2-frame gaps, shot-change snapping), translates with context, burns in or delivers sidecar files, and validates with a checker script. Use when the user asks for subtitles, captions, closed captions, SRT, VTT, a transcript with timecodes, translated subtitles, burned-in captions, or "add subtitles in Spanish".
license: MIT
metadata:
  author: Fruit Labs
  domain: motion-and-audio
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Subtitles and translation

You get subtitles that read comfortably and sit exactly on the speech: segmented by meaning, timed to the frame, within reading-speed limits, positioned out of the way of on-screen text, and validated by a script. Defaults follow the Netflix English timed-text and timing guidelines, which are the most detailed public standard; switch to a client or platform spec when one is given.

## Intake

1. **Source language and target languages?** Default: transcribe in the spoken language; translate only on request.
2. **Subtitles or captions (SDH)?** Default: subtitles (dialogue only). SDH adds speaker IDs and sound cues like `[door slams]`.
3. **Delivery:** sidecar file or burned in? Default: SRT for YouTube/players, VTT for web; burned in for Instagram/TikTok reels (styled, inside safe zones).
4. **Frame rate of the video?** Default: read it with `ffprobe` (needed for frame gaps and shot changes).
5. **Style spec?** Default: 42 CPL, 2 lines, 20 CPS (17 CPS for children), min 5/6 s, max 7 s, 2-frame gap.
6. **Glossary:** names, brand terms, terms not to translate. Default: build one from the script and ask about unknowns.

## Output levels

- **quick:** auto-transcribed SRT, segmented and checked with the script; no manual timing pass.
- **standard (default):** quick plus a manual timing pass against audio and shot changes, proofread, VTT copy.
- **detailed:** standard plus translations (one file per language, re-segmented, not just line-by-line), glossary, burned-in preview.
- **expert:** detailed plus SDH, forced-narrative subtitles for on-screen text, positioning for on-screen graphics, and a QC report per language.
- **Audience:** `beginner` gets the rules explained; `pro` gets files and the checker report; `client-ready` adds a QC sheet and glossary.

## Workflow

1. **Get the frame rate and shot changes.**
   `ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 video.mp4`
   Shot changes: `ffmpeg -i video.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep pts_time` (tune 0.2–0.4).
2. **Transcribe** with word timestamps (Whisper or the service's speech-to-text), or start from the approved script. Fix names with the glossary.
3. **Segment by sense.** One sentence or clause per subtitle. Break lines after punctuation, before conjunctions/prepositions. Never split article + noun, first + last name, verb + auxiliary/negation. Use one line unless the text exceeds the limit; prefer a bottom-heavy pyramid but never 1–2 words on top.
4. **Time.**
   - In-time on the first frame of speech (or within 1–2 frames).
   - Out-time ≥ 0.5 s after speech ends if nothing follows.
   - Minimum gap 2 frames. Gaps under 0.5 s: close them to 2 frames (chain).
   - Shot changes: snap in-times to a cut within 0.5 s after it; snap out-times to 2 frames before a cut within 0.5 s. Don't let a subtitle start or end 1–11 frames from a cut.
   - Duration: 5/6 s to 7 s.
5. **Reading speed.** CPS = characters (with spaces) ÷ seconds ≤ 20. If over: condense the wording (subtitles are not a transcript), then extend into a gap, then split.
6. **Check:** `python3 scripts/subcheck.py subs.srt --fps 25` (it reports CPL, lines, CPS, durations, gaps and overlaps; exit 1 on errors). Fix until 0 errors.
7. **Translate** (if asked): translate meaning, not lines. Re-segment and re-time for the target language (German/Finnish run 20–30 % longer; condense). Keep the glossary. Have a native speaker review client-facing translations.
8. **Convert / deliver:** `python3 scripts/subcheck.py subs.srt --to-vtt subs.vtt`. Burn in (reels): `ffmpeg -i video.mp4 -vf "subtitles=subs.srt:force_style='FontName=Helvetica,FontSize=18,Outline=1,Shadow=0,MarginV=60'" -c:a copy out.mp4` (needs ffmpeg with libass: `ffmpeg -filters | grep -w subtitles`; fallback in references/formats.md). Keep burned captions inside the platform's safe zone.
9. **Watch it.** Play with the sidecar in VLC and read along at normal speed.

## Quality bar

- [ ] ≤ 42 characters per line, ≤ 2 lines (or the client spec).
- [ ] ≤ 20 CPS adult / 17 CPS children.
- [ ] Every subtitle 5/6 s to 7 s.
- [ ] ≥ 2 frames between subtitles; no overlaps; small gaps chained.
- [ ] No in/out time 1–11 frames from a shot change (snapped).
- [ ] Line breaks follow grammar rules; no orphan words on top.
- [ ] Numbers style consistent (spell out one to ten, numerals 11+ in English).
- [ ] Positioned to avoid on-screen text (VTT `line:` setting or top placement).
- [ ] `subcheck.py` reports 0 errors; output attached.
- [ ] Translations reviewed by a fluent speaker before publishing.

## Common mistakes

- **Raw ASR as subtitles.** Auto transcripts are verbatim, unsegmented and too fast. Condense and re-segment.
- **Flicker at cuts.** A subtitle ending 3 frames after a cut flashes over the new shot. Snap to the cut.
- **Line-by-line translation.** Word order differs; translate the whole thought, then re-segment.
- **Ignoring frame rate.** Gap rules are in frames; a 25 fps file and a 30 fps file differ.
- **Burned captions under the UI.** On reels the bottom ~20 % is covered by captions and buttons; keep text above it.
- **Wrong encoding.** Save SRT/VTT as UTF-8 so accents and non-Latin scripts survive.
- **SRT timestamps with dots or VTT with commas.** SRT uses `00:00:01,000`; VTT uses `00:00:01.000` and starts with `WEBVTT`.

## Verify before done

1. Show the `subcheck.py` summary with 0 errors for every language file.
2. Play the video with subtitles and spot-check the first minute, one fast dialogue section and the last subtitle.
3. Proofread against the glossary and the intake answers.
4. For burned-in output, export frames at 3 subtitle times and look at placement.

## Handover

- `<title>.<lang>.srt` and/or `.vtt` per language (UTF-8), burned-in MP4s if asked.
- `glossary.csv`, QC report (checker output), notes on condensed lines.
- Remind the user that machine translation needs native review before publishing.

## Examples

1. "Make English subtitles for my 3-minute YouTube video." → transcribed, segmented, timed SRT with 0 checker errors, plus VTT.
2. "Translate these subtitles into Spanish and French." → re-segmented translations per language, glossary kept, checker reports.
3. "Burn captions into my reel, keep them out of the Instagram buttons." → styled burn-in above the bottom UI zone, frame checks.
4. "Fix this SRT, people say it's too fast to read." → CPS report, condensed lines, retimed into gaps, new report.

## References

- `references/timing-rules.md`: full timing, shot-change and segmentation rules with numbers. Read before manual timing.
- `references/formats.md`: SRT vs WebVTT syntax, cue settings, styling, burn-in.
- `references/sources.md`: URLs.
- `scripts/subcheck.py`: checker and SRT→VTT converter (stdlib only, tested).
- `examples/sample.srt`: a file with deliberate errors to see the checker output.
