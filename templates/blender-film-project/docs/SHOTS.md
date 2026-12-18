# Shot list: <duration> s, <BPM> BPM grid, 30 fps
Beat = <fps*60/BPM> f, bar = <4 beats> f. Frames are GLOBAL and 1-based. Cuts on bar lines; the drop lands on the hero reveal.
Each scene renders first-8 .. last+8 (handles for transitions). Product fills 40-70 % of frame. Titles are added in the edit.
Generate the empty table: `python3 beat_grid.py --bpm <BPM> --fps 30 --seconds <duration> --bars-per-shot 4 --md`

| # | frames | bars | shot (camera, lens, move) | on-beat actions | title (edit) | SFX cues (frame) | owner |
|---|---|---|---|---|---|---|---|
| S01 | 1-240 | 0-4 | Darkness, rim light travels along the edge; 100 mm, slow push 0.3 | glint on bar 4 downbeat (181) | none | rumble 1, whoosh 175 | agent A |
| S02 | 241-480 | 4-8 | Hero 3/4 orbit 40 deg, 85 mm f/4 | screen wakes on 301 | <BRAND> small, right | impact 241 | agent A |
| S03 | 481-720 | 8-12 | DROP: fast push + spin settle | impact 481, spin stops 600 | <PRODUCT NAME> | sub boom 481 | agent B |
| ... | | | | | | | |
| S0N | ...-<end> | | Hero end card, camera dead still last 30 f | final hit | <BRAND> . end card (hold ~5 s) | final hit | lead |

## Transitions
- Default: straight cut on the bar line. At most 1-2 designed transitions per 10 s.
- PX = parallax foreground wipe (an object crosses the lens over the last 6 + first 6 frames; camera keeps moving the same way).

## Claims to verify (from the official page, saved in reference/)
| claim | source | verified |
|---|---|---|
| <spec> | <url saved as file> | yes/no |

## Retime log
- If the music changes BPM after scenes are built: keep scenes on the old grid; retime keyframes at pack time
  (`farm_pack.py --retime K`, K = old BPM / new BPM). Never `frame_map_old/new` (it breaks image-sequence lookups).
