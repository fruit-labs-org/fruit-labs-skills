---
name: video-reels-shorts
description: Edits vertical short-form video (9:16, 1080x1920) for Instagram Reels, YouTube Shorts and TikTok: a hook in the first 1–2 seconds, tight pacing, burned-in captions placed inside each platform's safe zone, reframing from 16:9, loop-friendly endings and correct export. Use when the user asks for a "reel", "short", "TikTok", "vertical video", "9:16 version", "cut this into shorts", "add captions to my reel", or to repurpose a long video into clips.
license: MIT
metadata:
  author: Fruit Labs
  domain: video-editor
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Reels and Shorts (9:16)

You get a vertical video that stops the scroll in the first second, is understandable with the sound off, keeps every word and logo clear of the platform buttons, and exports in the right shape. The style stays simple and elegant: clean captions, few effects, soft music under the voice.

## Intake
1. **Source:** a long 16:9 video to cut down, or vertical footage? Default: cut from the long video, reframe to 9:16.
2. **Platforms:** default = all three (Reels, Shorts, TikTok) from one master, using the strictest safe zone.
3. **Length:** default 20–45 s (one idea). Shorts accept square/vertical uploads up to 3 minutes.
4. **Hook:** the one line or image that opens it? Default: pick the most surprising/useful line from the transcript and put it first.
5. **Captions:** style? Default: 2–4 words per cue, white semibold, soft shadow, centred in the safe zone (upper-middle), key word in the brand colour.
6. **Audio:** voice-led or music-led? Default: voice-led with soft music ducked under it; music-led cuts follow the bar grid.

## Output levels
- **quick:** one 9:16 clip, auto captions corrected, H.264 export.
- **standard (default):** hook-first edit, reframed per shot, checked captions inside the safe zone, music ducked, cover frame pick, 1080x1920 H.264.
- **detailed:** standard + 3 hook variants (A/B), SRT file, per-platform caption/description text.
- **expert:** detailed + a batch of clips from one long video with a clip table (timecodes, hook, score), consistent template.
- **Audience:** `beginner` = why each choice; `pro` = timecodes + settings; `client-ready` = preview links + caption text.

## Workflow
1. **Find the clips.** Transcribe the source (NLE transcript or Whisper). List candidate moments: `start | end | hook line | why it works`. Each clip = one idea with a payoff.
2. **Hook (0–2 s).** Start mid-action or on the strongest line. No logos, no "hi guys", no slow fade-in. On-screen hook text ≤ 7 words if the first line isn't self-explanatory.
3. **Reframe to 9:16.** Sequence 1080x1920 at the source fps. Per shot, keep the subject's eyes in the upper third; use auto-reframe (Premiere Auto Reframe, Resolve Smart Reframe, or the `premiere-mcp-editing` face-follow tool) and then correct every shot by eye. Fill with b-roll when the subject leaves frame.
4. **Tighten.** Remove pauses and filler (silence detection, then listen); keep breaths that sound natural. Average shot 1–3 s; a visual change at least every 3–4 s.
5. **Captions.** Generate, then proofread every word (names, numbers, brand spellings). 2–4 words per cue, 1–2 lines, never covering the face or mouth. Keep them in the safe box (below).
6. **Safe zones (1080x1920).** Meta's Reels guidance: keep text and logos out of the top 14 % (≈270 px), bottom 35 % (≈670 px) and 6 % each side (≈65 px). This also clears the TikTok and Shorts UI in practice. Text box: x 65–1015, y 270–1250. Render an overlay of this box and check every caption against it.
7. **Sound.** Voice ≈ −14 LUFS integrated, music 12–18 dB under voice, no music under the first word if it muddies the hook. Trending audio only where the licence allows (business accounts have restricted music libraries).
8. **Ending.** End on the payoff or loop back to the opening frame; no 5-second end card (one short CTA line in the safe zone is enough).
9. **Export.** 1080x1920, H.264 High, same fps as source, AAC 48 kHz, `+faststart` (`ffmpeg-finishing-master`, target `vertical` or encode the 9:16 sequence). Pick a cover frame with the face and the hook text inside the centre 1080x1350 area (the profile grid crops to 4:5 or smaller).

## Quality bar
- [ ] First frame is meaningful (no black, no logo-only); hook lands within 2 s.
- [ ] Every caption word is correct (proofread against audio), max 2 lines, inside the safe box (top 14 %, bottom 35 %, 6 % sides).
- [ ] Faces never cut by the frame edge on reframed shots; eyes in the upper third.
- [ ] Understandable with sound off (captions + visuals).
- [ ] Voice intelligible on phone speakers; music clearly under the voice.
- [ ] 1080x1920, 9:16, H.264, AAC 48 kHz; length matches platform rule (Shorts ≤ 3 min).
- [ ] Cover frame works cropped to 4:5 and 1:1.
- [ ] Music licence valid for the account type and platform.

## Common mistakes
- **Captions under the buttons.** Bottom text gets covered by the caption/description and CTA. Fix: keep the bottom 35 % clear; check with the overlay.
- **Auto captions trusted.** Names and numbers are wrong. Fix: proofread every cue against the audio.
- **Lazy centre crop.** Heads cut off, subject drifts out. Fix: reframe per shot, keyframe when the subject moves.
- **Slow intro.** Viewers swipe in about a second. Fix: cut the first 2–5 s of most raw clips.
- **Effect overload** (zooms every line, emoji pop-ups, sound-effect spam). Fix: one subtle punch-in for emphasis, clean captions.
- **Exporting 16:9 with bars.** Fix: real 1080x1920 sequence.

## Verify before done
- Export 3 stills (0.5 s, middle, last second) with the safe-zone overlay composited on top; show them.
- Play the export on a phone-size preview with sound off, then on.
- ffprobe: 1080x1920, fps, duration ≤ the platform limit, AAC 48 kHz.
- Proofread captions again from the export, not the timeline.

## Handover
- `<clip>_1080x1920.mp4` per clip, `.srt` per clip, cover frame PNG, caption + description text per platform, clip table (source timecodes).

## Examples
- "Cut 5 reels from this 30-minute podcast." → clip table with hooks, 5 reframed 9:16 clips with checked captions, SRTs, covers.
- "Make a 9:16 version of my product film for Reels and Shorts." → reframed per shot, titles moved into the safe zone, shorter music edit, H.264 export.
- "Add captions to this vertical video, but keep them out of the way of the buttons." → 2–4 word cues inside the safe box, proofread, overlay stills shown.

## References
- `references/safe-zones-and-specs.md`: safe-zone pixel boxes, platform length/spec notes, caption style numbers; read at steps 5–9.
- `references/sources.md`: sources and unverified items.
- Related: `premiere-mcp-editing`, `video-monthly-reel-pack`, `subtitles-translation`.
