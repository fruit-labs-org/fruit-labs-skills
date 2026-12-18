---
name: premiere-mcp-editing
description: Drives Adobe Premiere Pro from an AI agent through an MCP server: imports media, assembles jump cuts from transcripts or silence detection, adds captions, reframes to vertical 9:16, places b-roll and titles, checks frames and exports, step by step and visible in Premiere. It never saves, overwrites or deletes without being asked. Use when the user says "edit this in Premiere", "use the Premiere MCP", "make a reel in Premiere", "auto-cut the silences", "add captions in Premiere", "reframe to vertical", or "export the sequence".
license: MIT
metadata:
  author: Fruit Labs
  domain: video-editor
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Premiere Pro editing through MCP

You get a real Premiere Pro timeline built by the agent while the user watches: clean jump cuts, proofread captions, vertical reframes, b-roll and an export, each step checked with an exported frame. The user's project stays safe: the agent never saves, saves-as over, removes items or deletes sequences unless the user asks for that specific action.

## Intake
1. **Which project and sequence?** Default: the open project and its active sequence; never open another project without asking (it can close unsaved work).
2. **Goal:** talking-head reel, cut-down, captions only, vertical version, or full edit? Default: talking-head reel.
3. **House style:** does the server expose a style guide (e.g. a `get_reel_style` tool) or does the user have a reference edit? Default: read the server's style first and follow it.
4. **Captions source:** an SRT whose timings match the speech, or transcribe? Default: transcribe the clip, then proofread.
5. **Export preset:** default H.264 "Match Source – High bitrate" `.epr`; ask for a path if none is known.
6. **Where may files be written?** Default: a folder the user names (outputs, XML, frames); never inside the media folders.

## Output levels
- **quick:** one operation (e.g. captions or a silence-cut) and a checked frame.
- **standard (default):** rough cut + captions + b-roll/close-ups + frames checked + export.
- **detailed:** standard + vertical reframe version, SRT file, markers with notes for the editor.
- **expert:** detailed + reusable bins/sequence presets, interchange export (XML/OTIO) for finishing elsewhere.
- **Audience:** `beginner` narrates what is happening in Premiere; `pro` reports tool calls and timecodes; `client-ready` reports results with frames only.

## Workflow
Tool names below are from one Premiere MCP server; other servers use similar names. List the server's tools first and map them.
1. **Look before touching.** `get_project`, `list_items`, `get_sequence_info` / `get_timeline`. Report what's there. If the server has a style tool (`get_reel_style`), read it now.
2. **Organise.** `create_bin` for the job; `import_media` new files into it. Never move or rename the user's existing items unless asked.
3. **Rough cut.**
   - Silence-based: `detect_silence` (path, `noiseDb` ≈ −35, `minSilence` ≈ 0.35 s, `padding` ≈ 0.08 s) → feed the keep ranges to `assemble_ranges` on a new or empty sequence.
   - Transcript-based: `transcribe_clip` → choose sentences → `assemble_ranges` with their times.
   - Listen back: cut points must not clip word starts; widen padding if they do.
4. **Vertical version.** `reframe_vertical` makes a 1080x1920 file whose crop follows the largest face; import it and use it in a 1080x1920 sequence (`create_sequence` / `set_sequence_size`). Check frames where two people or no faces appear; fix by hand (`set_effect_param` on Motion position, keyframes).
5. **Captions.** From proofread cues (2–4 words, timings matching speech): `add_captions` with a caption `.mogrt` on an **empty** video track (it overwrites what is on that track), or `write_srt` for a caption track the user imports. Check spelling of names and numbers before placing.
6. **B-roll, close-ups, titles.** `place_clip` on an upper track at the sentence it illustrates; close-ups by scaling ~1.2x for emphasis once or twice; `insert_mogrt` + `set_mogrt_text` for titles. Keep transitions few and motivated; hard cuts on the talking head. If the server has a one-shot builder (`build_reel`: captions, shade, b-roll transitions → timeline XML), use it, then `import_media` the XML into the job bin and `open_sequence`.
7. **Audio.** Mute duplicate voice tracks (`set_track_mute`) if a clip imports on two tracks; music under the voice; normalise at export if needed.
8. **Check.** `export_frame` at a talking-head moment, each b-roll window, each caption style and the last second; look at every frame and fix before moving on.
9. **Export.** `export_sequence` with the agreed `.epr` to the agreed path (or `render_media`). Probe the file (1080x1920 or 16:9 as intended, duration, audio).
10. **Stop.** Tell the user what changed. Ask whether to save; only call `save_project` / `save_project_as` after a clear yes.

## Quality bar
- [ ] Nothing saved, overwritten, removed or deleted without an explicit request for that action.
- [ ] Existing user sequences untouched; new work in a new bin/sequence.
- [ ] No clipped word starts/ends at jump cuts (listened at each cut).
- [ ] Captions proofread; timings match speech (spot-check 3 cues against the audio); inside the safe zone for vertical (top 14 %, bottom 35 %, 6 % sides).
- [ ] Reframed shots keep faces fully in frame (checked frames).
- [ ] Every claimed step verified with `export_frame` or a probe of the output.
- [ ] Export matches the requested size, fps and duration.

## Common mistakes
- **Saving or deleting "to be tidy".** It destroys the user's undo history and work. Fix: never; ask.
- **`add_captions` on a used track** overwrites clips. Fix: add an empty track first (`add_track`).
- **Evenly spaced SRT timings** (placeholders) look plausible but drift from speech. Fix: check cue times against the audio; say so if they are placeholders.
- **Doubled voice** from dual-mono imports. Fix: mute the second track.
- **Opening another project** can prompt or close unsaved work. Fix: ask first.
- **Trusting the face-follow crop** on group shots or product close-ups. Fix: check frames, keyframe by hand.
- **Batch of silent operations** with no visible progress. Fix: one step at a time, report and show a frame.

## Verify before done
- Show the exported frames (one per section) and say what each shows.
- Show the export's ffprobe (size, fps, duration, audio).
- List every tool call that changed the project, and confirm no save/delete happened unless asked.

## Handover
- Exported video(s), SRT, frames used for checks, the new bin/sequence names, the `.epr` used, and a note "project not saved — save when you're happy" (or the save path if the user asked to save).

## Examples
- "In Premiere, cut the silences from this interview and add captions." → new sequence from `detect_silence` ranges, proofread captions on an empty track, frames shown, not saved.
- "Make a vertical reel from the open sequence's main clip with b-roll from this folder." → reframed 9:16 clip, b-roll at matching sentences, captions, export, frames.
- "Export the active sequence for YouTube." → `export_sequence` with the H.264 high-bitrate preset, probe report.
- "Save it as v2 next to the original." → only now `save_project_as` to the named path.

## References
- `references/mcp-tool-map.md`: task → tool mapping, parameter tips, safe vs destructive tools; read at step 1.
- `references/sources.md`: sources and unverified items.
- Related: `video-reels-shorts`, `video-monthly-reel-pack`, `subtitles-translation`.
