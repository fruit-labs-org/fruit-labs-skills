# Spec defaults (use only when the brief is silent; say so in the report)

| Item | Default | How to measure |
|---|---|---|
| Container/codec (web) | MP4, H.264, yuv420p, AAC | `ffprobe -show_streams` |
| Frame rate | Constant, equal to source/brief | compare `r_frame_rate` and `avg_frame_rate` |
| Duration tolerance | ± 1 frame | `ffprobe -show_format` |
| Loudness (web video) | -14 LUFS integrated | ffmpeg `ebur128` filter (in script) |
| True peak | ≤ -1 dBTP | same |
| Stills cadence | every 10 s plus every cut | script `--interval`, `--scene` |
| Cut detection | scene score 0.3 | script `--scene` |
| Sequence gaps | none; size < 50% of median flagged | `frame_sequence_gaps.py --small-ratio` |

Platform loudness targets are community-reported for some services; confirm the destination's current guidance (see `sources.md`).
