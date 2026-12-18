# Premiere MCP tool map

Names are from one Premiere Pro MCP server; map them to your server's tool list first.

## Read-only (safe any time)
`get_project`, `list_items`, `get_item_info`, `get_selected_items`, `get_sequence_info`, `get_timeline`, `get_clip_info`, `get_clip_effects`, `list_markers`, `list_available_effects`, `get_mogrt_folder`, `get_mogrt_text`, `get_transcript`, `get_reel_style`, `export_frame` (writes a still only).

## Analysis (writes nothing to the project)
- `detect_silence(path, noiseDb, minSilence, padding)` → keep ranges. Start: −35 dB, 0.35 s, 0.08 s. Noisy rooms: −30 dB. Fast talkers: minSilence 0.25 s.
- `transcribe_clip(itemId, language)` → words with times.
- `detect_scene_cuts` → cut list for re-editing a finished video.

## Builds (change the project, reversible with Undo)
- `create_bin`, `import_media`, `create_sequence`, `create_sequence_from_preset`, `set_sequence_size`, `add_track`.
- `assemble_ranges(itemId, ranges[])`: appends parts of one source in order (jump cuts); clears that clip's source in/out.
- `place_clip`, `move_clip`, `trim_clip`, `split_clip`, `duplicate_clip`, `scale_to_frame`.
- `add_captions(path .mogrt, cues[], videoTrack)`: one mogrt per cue; **overwrites** the track's contents → use an empty track.
- `write_srt(outputPath, cues[])`: SRT for a native caption track.
- `insert_mogrt`, `set_mogrt_text`, `add_effect`, `set_effect_param`, `add_keyframe`, `add_transition`.
- `reframe_vertical(path, outputPath)`: new 1080x1920 file following the largest face.
- `build_reel(...)`: house-style captions, shade, b-roll transitions → timeline XML to import.
- `set_track_mute`, `set_clip_enabled`, `add_marker`, `set_color_label`.

## Output
- `export_sequence(outputPath, presetPath .epr, useMediaEncoder)`, `render_media`, `export_interchange` (XML/OTIO), `render_speed_ramp`.

## Destructive or risky (only on an explicit request for that action)
`save_project`, `save_project_as`, `remove_clips`, `remove_items`, `delete_sequence`, `remove_effect`, `remove_transition`, `remove_marker`, `remove_keyframe`, `relink_media`, `open_project` (may close current work), `rename_*` on the user's existing items.

## A proven reel rhythm (house style example)
- Talking head full frame with a slow push-in; one ~1.2x close-up for emphasis.
- 4–5 b-roll windows of 3–5 s, about a third of the runtime, placed by what is said; opening 3 s and the call to action stay on the speaker.
- Transitions only into and out of b-roll, varied (zoom blur, whip, light leak); hard cuts on the speaker.
- Two-line talking-head captions: small line then large line; b-roll captions one cue at a time on a tight box.
