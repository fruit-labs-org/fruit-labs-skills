# Timing and camera moves

## Beat maths (30 fps)
| BPM | beat (f) | bar (f) | bar (s) |
|---|---|---|---|
| 90 | 20 | 80 | 2.67 |
| 100 | 18 | 72 | 2.40 |
| 120 | 15 | 60 | 2.00 |
| 128 | 14.06 | 56.25 | 1.875 |
| 140 | 12.86 | 51.43 | 1.71 |
At 24 fps multiply by 0.8. Prefer BPMs that give whole-frame beats (90, 100, 120 at 30 fps) when choosing music.

## Move menu
| Move | Lens | Amount over 4 bars | Use |
|---|---|---|---|
| Push-in | 85–100 mm | 20–40 % of distance | Reveal, attention to a feature |
| Orbit | 85 mm | 30–120° | Show form, reflections sliding on chamfers |
| Slide (truck) | 100–135 mm | 0.1–0.3 × product size | Parallax over details |
| Crane | 50–85 mm | 0.2–0.5 × product size | Establishing, end card |
| Whip orbit | 50 mm | 90–180° in 8–12 f | Energy hit (sports, drop), needs motion blur |
| Dead still | any | 0 | End card hold (last 30 f) |

## Easing
- Default: Bezier, AUTO_CLAMPED handles. Ease in/out both ends; for a cut mid-move keep speed (move the key outside the range or use a handle frame key).
- Micro-drift: NOISE F-modifier, scale 30–60 frames, strength 1–3 mm (real scale). Different phase per axis.
- Focus pulls on beats: animate `dof.focus_distance` or move the focus empty; 6–10 frames ease.

## Parallax wipe (transition that hides the cut)
- A foreground object (rock, dust card, dark blade) parented to the camera crosses the lens: off-screen at cut−6, fully covering at the cut, off-screen at cut+6.
- Oversize it 1.3–1.7× the frame width at its depth so an irregular silhouette still covers the cut frame.
- Keep the camera moving in the same screen direction across the cut on both sides.
- Hide it in render outside its 13 frames so it never photobombs.

## Retime
- K = old_BPM / new_BPM; new = (old − 1)·K + 1 for key `co.x`, `handle_left.x`, `handle_right.x`.
- Also: NOISE modifier `scale *= K`, `offset` mapped; restricted ranges mapped; scene range mapped and clipped to the film length.
- Image sequences that are numbered on the new timeline then line up; set `frame_start=1, frame_offset=0, frame_duration=film length` on each image user.
- Simulations (FLIP, cloth) cannot be retimed by scaling keys: rebuild them natively on the new timeline.

## Blender 5 action API (Python)
```python
def fcurves(action):
    if hasattr(action, "layers"):
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    yield from bag.fcurves
    else:
        yield from action.fcurves          # Blender < 4.4 files
```
- Creating channels directly: `bpy_extras.anim_utils.action_ensure_channelbag_for_slot(action, slot).fcurves.new(...)`.
- `keyframe_insert()` still works and creates the layer/strip/slot for you; it is the simplest path for scripts.
