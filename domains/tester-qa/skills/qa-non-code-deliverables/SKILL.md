---
name: qa-non-code-deliverables
description: Runs QA on deliverables that are not code: rendered video, image sequences, audio, PDFs and documents, 3D exports, design files, translated copy and print files. Produces a spec-based checklist, spot-check evidence (stills, contact sheets, loudness readings, frame-gap report) and a pass/fail sign-off. Use when the user asks to "QA this video", "check the render", "review the export before I send it", "are there missing frames", "check loudness", "proof this PDF", "final check on the deliverables", or "make sure the files match the brief".
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# QA for non-code deliverables

Produces a written pass/fail check of finished creative or document deliverables against the brief and the delivery spec, with evidence a client can see: measured specs, sampled frames, loudness numbers, gap reports and a checked list. The standard is "measured, looked at, and matched to the brief", never "it exported without errors".

## Intake
1. **Deliverables and brief**: files or folder, and the written spec (resolution, frame rate, format, length, loudness, page size, language). Default: **read the brief; where it is silent use the defaults in `references/spec-defaults.md` and say so**.
2. **Destination**: web, social platform, broadcast, print, client review? Default: **web/social video: H.264 MP4, -14 LUFS integrated, true peak ≤ -1 dBTP**.
3. **Must-not-fail items**: names, dates, legal text, logos, prices shown as placeholders. Default: **brand/name spellings and every on-screen text**.
4. **Evidence depth**: see Output levels. Default: **standard**.
5. **Tools available**: `ffmpeg`/`ffprobe` installed? Default: **check; if missing, report and use visual checks only, do not install without asking**.

## Output levels
- **quick**: `ffprobe` specs vs brief plus 6 sampled stills; pass/fail list.
- **standard** (default): full run of `scripts/video_spotcheck.sh` (specs, stills every 10 s, cut frames, contact sheets, loudness) plus checklist for the file type from `references/checklists.md`.
- **detailed**: standard plus frame-by-frame review at every cut, text/spelling read on every frame with text, audio listening notes by a human, image-sequence gap check.
- **expert**: detailed plus colour-tag and range verification, platform re-encode test, versioned issue log with re-check rounds.
- Audience: **beginner** explains each measurement; **pro** table of numbers; **client-ready** one-page summary with annotated frames.

## Workflow
1. **Collect inputs**: list files with sizes and dates; record the brief's spec as a table (`spec.md`). Never modify the originals; work on copies or write outputs to a new folder.
2. **Video/audio**: `bash scripts/video_spotcheck.sh INPUT.mp4 /path/to/qa-out --interval 10`. It reads the input only, asks before using a non-empty output folder, and writes `specs.txt`, `stills/`, `cuts/`, contact sheets, `loudness.txt`, `summary.md`.
3. **Compare** `specs.txt` to the brief: resolution, frame rate (constant, not variable), codec/container, pixel format, colour tags, audio channels and sample rate, duration (± one frame).
4. **Look at the pictures**: open contact sheets, then full-size stills at cuts and on every text frame. Check text spelling and safe margins, logo, black or frozen frames, flicker, wrong aspect, burned-in timecodes or watermarks left in.
5. **Frame sequences**: `python3 scripts/frame_sequence_gaps.py /path/to/render --json` reports missing, zero-byte and undersized frames. Open every flagged frame. Exit 1 means fix before assembling.
6. **Audio**: loudness numbers come from the script; **a human must listen** (clipping, hum, music over speech, sync). Agents cannot hear; mark this item "needs human ear" if no one has listened.
7. **Documents/PDF/print/3D/design/translation**: apply the matching checklist in `references/checklists.md` (fonts embedded, page count, bleed, colour space, links, unit scale, naming, glossary terms).
8. **Log issues** one per line: file, timestamp or page, what, severity (blocker/major/minor), screenshot name. Use `qa-bug-reports-triage` format when issues go to a tracker.
9. **Re-check** after fixes: re-run the same scripts, never just the changed part, and record round 2 results.
10. **Sign-off**: pass only when every blocker/major is closed and every must-not-fail item is ticked with evidence.

## Quality bar
- [ ] Every brief requirement is mapped to a measured value or an observed frame/page (yes/no each).
- [ ] Frame rate, resolution, duration and codec match the spec.
- [ ] Loudness measured per EBU R128 method; web target -14 LUFS integrated unless the brief says otherwise; true peak ≤ -1 dBTP.
- [ ] Every on-screen text frame has been read against the approved copy.
- [ ] No missing or zero-byte frames in sequences.
- [ ] Contact sheet and cut frames reviewed by a person or agent looking at the images.
- [ ] Audio listened to by a human, or explicitly marked not done.
- [ ] Originals untouched; outputs in a separate folder.
- [ ] Documents: fonts embedded, links work, accessibility tags/alt text if required (PDF/UA, WCAG 2.2).

## Common mistakes
- **"Rendered with no errors" treated as pass.** Renders succeed with black frames or missing textures. Fix: sample and measure.
- **Judging loudness by ear on laptop speakers.** Fix: measure integrated LUFS and true peak.
- **Checking only the first and last seconds.** Faults hide mid-file. Fix: interval stills plus every cut.
- **Variable frame rate from screen recordings.** Causes drift in editors. Fix: check `r_frame_rate` vs `avg_frame_rate`; request constant.
- **Wrong colour tags.** Colours shift between players. Fix: check primaries/transfer/matrix tags and range.
- **Spell-checking the script, not the screen.** Typos are introduced in the edit. Fix: read frames.
- **Re-checking only the fixed item.** Fixes regress other things. Fix: re-run the full check.
- **Agent claiming it checked audio.** Fix: mark "needs human ear".

## Verify before done
1. Attach `summary.md`, `specs.txt`, contact sheet and `loudness.txt` (or the gap report) to the QA report.
2. Show the spec table with measured value, expected value and pass/fail for each row.
3. Show at least three full-size frames you actually viewed, including one text frame.
4. Show the issue list with counts by severity and the round-2 result if fixes were made.

## Handover
- `qa-report.md`: verdict, spec table, issue list, evidence index.
- `qa-out/` folder from the scripts.
- Sign-off line for the client: files checked (names, sizes), date, verdict, open minor issues.

## Examples
1. "QA this 90-second explainer video before I send it to the client." → Standard video check, spec table, contact sheet, loudness, text-frame read, sign-off.
2. "Our 3D animation render finished overnight. Are any frames missing?" → Frame-gap report, flagged frame review, re-render list.
3. "Proof this 24-page PDF brochure for print." → PDF/print checklist: fonts, bleed, colour space, links, page count, copy proof.
4. "Check these translated subtitles and the final export match the brief." → Subtitle timing and glossary check plus video spec check.

## References
- `references/checklists.md`: per-file-type checklists; read at step 7.
- `references/spec-defaults.md`: defaults and how each is measured; read at step 3.
- `references/sources.md`: standards and tool docs.
- `scripts/video_spotcheck.sh`, `scripts/frame_sequence_gaps.py`: read-only helpers; run with `--help` first.
