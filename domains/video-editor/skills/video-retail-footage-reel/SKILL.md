---
name: video-retail-footage-reel
description: Edits a shop or product reel (9:16) from real camera footage, with the product as the hero, smooth slow motion, shake removal, grade, beat-cut music and a logo ending. Use when the user asks for a "shop reel", "saree reel", "clothing ad", "jewellery or product reel", "showroom video", "make an ad from these clips", "slow motion product video", or "stabilise this footage", including owner-speaking shop videos.
license: MIT
metadata:
  author: Fruit Labs
  domain: video-editor
  level: proven
  version: 1.0.0
  last_verified: 2026-12-29
---

# Retail reel from real footage (9:16)

You get a vertical ad under 60 seconds where the product looks rich and moves smoothly, cuts follow the music, and the style matches what the shop asked for.

## Intake
1. **Style:** catalogue (product shots on a beat) or owner-speaking? Default: copy the shop's own reference.
2. **Length:** default 30–45 s, never over 60 s.
3. **Items:** which products, in what order, and each one's correct name? Ask early.
4. **Text:** spelling of the shop name, phone, city? No default.
5. **Music:** default: licensed or self-made; offer two tracks.

## Output levels
- **quick:** cut list from contact sheets and one rough cut.
- **standard (default):** graded, stabilised, slow-motion reel with music, titles and logo ending.
- **detailed:** standard + two music options, cover, SRT, caption.
- **expert:** a reusable template and shot-list scripts for a series.
- **Audience:** `beginner` = why each choice; `pro` = timecodes and settings; `client-ready` = preview link and list of requests with their status.

## Workflow
1. **List the requests** from the brief or voice message, one line each.
2. **Measure the shop's own reference** before anything: shot lengths, share of time the owner is on camera, text style, transitions, music tempo and level. Do not borrow a style from a different kind of reel.
3. **Check space, then ingest.** Unpack large archives one clip at a time. Make small proxies.
4. **Contact sheets** to find the best movements (fabric sweeps, turns, close-ups):
   ```bash
   ffmpeg -i clip.mp4 -vf "fps=5/2,scale=270:-2,tile=5x4" -frames:v 1 sheet.png
   ```
   One picture every 0.4 s. Choose shots before cutting.
5. **Structure (catalogue).** Short intro with title, then per item 2–4 shots: full look, half body touching the detail, turn or smile, material close-up. Logo card at the end. Open full screen, no grid or collage, unless the reference has one.
6. **Slow motion from the 4K original.** 50 fps footage on a 25 fps timeline is true 50 % speed: `setpts=2*PTS,fps=25`. To go slower, interpolate and check for warped edges:
   ```bash
   ffmpeg -i in.mp4 -an -vf "deshake,minterpolate=fps=100:mi_mode=mci,setpts=4*PTS,fps=25" out.mp4
   ```
   This gives 25 % speed from a 50 fps source with no audio. About 35 % holds up on moving cloth, 24–30 % on close-ups; below 30 % a standing person starts to look like a photo. For stronger shake use the `vidstabdetect` then `vidstabtransform` filters (needs an FFmpeg build with libvidstab).
7. **Grade** warm and gentle; check the product colour against the real item.
8. **Music and cuts.** Cut on the beat. At 25 fps, 125 BPM = 12 frames a beat and 93.75 BPM = 16 frames, so cuts land on whole frames.
9. **Titles.** Simple and subtle. A bottom gradient, if used, stays on for the whole film.
10. **Owner-speaking style** (when asked): owner on screen about 60 %, 3–7 s shots, plain cuts, product B-roll over the voice, small subtitles and name line, soft music without drums about 13 dB under the voice, rising at the logo.
11. **Export** 1080x1920 (or the source's higher resolution), H.264, AAC 48 kHz, `+faststart`.

## Quality bar
- [ ] Under 60 s; the product is the largest thing in most shots.
- [ ] Slow motion has no warping, ghosting or frozen look.
- [ ] No visible hand shake; no frame-edge gaps after stabilising.
- [ ] Cuts fall on the beat (catalogue style).
- [ ] Product colours true to life; names and phone number proofread.
- [ ] Every spoken sentence complete and audible.
- [ ] Music licence covers business advertising.

## Common mistakes
- **Fast cutting.** About 2 s per item was rejected: fabric and detail need time. Fix: slow motion, 2–3 shots or more per item.
- **Slow music to feel premium.** It makes the reel feel longer. Fix: slow the picture, keep a steady lively beat.
- **Wrong reference style.** Beat, titles and flashes on an owner-speaking reel failed repeatedly. Fix: measure first.
- **Effects everywhere.** Fix: plain cuts within one item; at most a short (about 0.3 s) warm light flash between sections if the reference has it.
- **Dropped frames from hardware decoding** on some camera files. Fix: decode in software and compare frame counts.
- **Disk full or machine stalls.** Fix: check free space; run no more than 2–3 FFmpeg jobs at once.
- **Lost voice or clipped sentence endings** after mixing. Fix: transcribe each sentence from the finished mix.

## Verify before done
- `ffprobe` the export: size, fps, duration, audio stream.
- Frame sheet of the whole export; watch once at full speed with sound and once muted.
- Compare transcript of the final mix with the source sentences.
- Tick every request from step 1.

## Handover
- Final video, cover, caption, music licence note, project files and shot list.

## Examples
- "Make a reel from these showroom clips, like this sample." → measured reference, cut list, 9:16 reel with slow motion and logo ending.
- "The footage is shaky and too fast, fix it." → stabilised, interpolated slow motion with before and after clips.
- "Our owner explains the collection; make it a reel." → owner-speaking edit with B-roll, subtitles and soft music.

## References
- `references/sources.md`: filter and platform docs; read at steps 6 and 11.
- Related: `video-reels-shorts`, `ffmpeg-finishing-master`.
