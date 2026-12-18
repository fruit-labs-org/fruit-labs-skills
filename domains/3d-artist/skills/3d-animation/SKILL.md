---
name: 3d-animation
description: Animates products and cameras in Blender with weighted, motion-control style moves synced to music. Covers beat grids from BPM, shot timing on bar lines, camera push, orbit, slide and crane with eased keys and micro-drift, Blender 5 layered (slotted) actions in Python, motion blur, parallax wipes, retiming to a new BPM, and baking motion per frame. Use it when the user asks to animate a product, add a camera move, sync cuts or hits to the music beat, fix robotic or jittery motion, retime an animation, or script keyframes in Blender 4.4/5.x.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# 3D animation: cameras, keys and beat sync

You get product and camera animation that feels shot on a motion-control rig, with every hit landing on the music. It uses eased Bezier keys, purposeful moves, real motion blur, and cuts on bar lines. All of it is scripted, so it survives rebuilds and retiming. The method was proven on paid product films at 100 and 120 BPM, including a mid-project music change that retimed 12 built scenes by ×1.2 without re-animating them.

## Intake

| Question | Default |
|---|---|
| Music BPM and where bar 1 starts? | Read the BPM from the track or its listing; bar 1 at frame 1 |
| fps? | 30 (pick 24 for a filmic feel; never change it after building) |
| Mood: calm premium or punchy? | Calm premium: slow pushes and orbits, 1 move per shot |
| Shot length? | 4 bars per shot (8 s at 120 BPM) |
| Transitions? | Straight cuts on bar lines; a parallax wipe at most every 10 s |

## Output levels

- **quick**: beat grid plus a shot table with frame ranges and a move per shot (no Blender).
- **standard** (default): camera and product keys for every shot, eased, motion blur on, proofs at the first, middle and last frame.
- **detailed**: standard plus on-beat secondary actions (screen wakes, button presses, link snaps), micro-drift, focus pulls, and parallax wipes at the cuts.
- **expert**: detailed plus motion baked per frame for farm safety, a retime path for a music change, and an animatic (playblast-style render at 25 %) cut to the music.
- **Audience:** `beginner` explains easing and beats; `pro` gets frame numbers; `client-ready` gets an animatic MP4 with the music.

## Workflow

1. **Beat grid.** `python3 scripts/beat_grid.py --bpm 120 --fps 30 --seconds 60 --bars-per-shot 4 --md`
   - beat = fps×60/BPM frames (120 BPM at 30 fps gives 15 f per beat and 60 f per bar).
   - If the beat is not a whole number of frames (128 BPM gives 14.06 f), round each key to its own nearest frame. Never accumulate the rounding.
2. **Shot table into `docs/SHOTS.md`.** Use global frames, cuts on bar lines, and actions on downbeats. The drop and the hero reveal share one frame.
3. **Camera.** Use one purposeful move per shot:
   `blender -b scene.blend --python scripts/camera_move.py -- --move push|orbit|slide|crane --start A --end B --amount 0.35 --drift 0.0015 --fstop 4 --save out.blend --render-frames A,M,B --render-dir previews --percent 25`
   - Lenses: 85–135 mm for hero shots, 60–100 mm macro for details, 35–50 mm only for establishing shots.
   - Moves: push 20–40 % of the distance, orbit 30–120° over 4 bars.
   - Track To a target empty, and animate the target as well as the camera.
4. **Product motion.**
   - Use eased Bezier keys with AUTO_CLAMPED handles. Clamped handles prevent overshoot. Use no springs or bounces unless the brief is playful.
   - Keep some speed at the cuts, so motion carries across the edit.
5. **Python in Blender 5: layered actions.** `action.fcurves` is gone. Iterate `action.layers → strips → channelbags → fcurves` (helper in `scripts/camera_move.py` and in the template's `lib/assemble.py`). The object and its data can share one action through slots, so filter by `data_path`.
6. **Motion blur.**
   - `scene.render.use_motion_blur = True`, shutter 0.5 (180°).
   - For EEVEE, raise `scene.eevee.motion_blur_steps` for fast spins.
   - For FLIP water, turn on speed vectors (`use_speed_vectors`).
7. **Bake for the farm** when motion comes from drivers, constraints or Python: bake to keys per frame, so every worker computes the same pose.
8. **Retime to new music.** K = old BPM / new BPM. Scale keyframes and handles: `new = (old − 1) × K + 1`. Also scale NOISE modifiers and restricted ranges. Do it at pack time (`render-farm/scripts/farm_pack.py --retime K`). Never use `frame_map_old/new`: it also remaps image-sequence lookups (screens go magenta).
9. **Proof.** Render the first, middle and last frame plus every on-beat action frame, and check against SHOTS.md. For an animatic, render at 25 % and lay the frames over the music in ffmpeg.

## Quality bar

- [ ] Every cut is on a bar line and every listed action on its exact frame (checked by rendering that frame).
- [ ] No LINEAR interpolation on camera or product (except constant spins and wipes through a cut).
- [ ] No overshoot: AUTO_CLAMPED or VECTOR handles; the graph has no bumps past the end values.
- [ ] One camera move per shot; at most 1–2 designed transitions per 10 s.
- [ ] Motion blur on (shutter 0.5); fast spins do not strobe at 100 % crop.
- [ ] Camera never leaves the set (for example outside a cylinder backdrop) at any frame in the range, handles included.
- [ ] Scene frame range = shot ± 8 handle frames.
- [ ] After a retime, image sequences on screens still show the right frame (checked on 3 frames).

## Common mistakes

- **Robotic constant-speed orbits.** Ease in and out, add 1–2 mm micro-drift (NOISE modifier), and let speed carry through cuts.
- **Overshoot from AUTO handles.** Keys with the same value still bulge. Use AUTO_CLAMPED.
- **`action.fcurves` AttributeError in Blender 5.** Use the layered iteration, and keep a fallback for old files.
- **Retiming with `frame_map_old/new`.** Screen image sequences look up the old frame. Scale keys instead.
- **Keys on fractional beats drifting.** Accumulating 14.0625 f per beat walks half a frame off by bar 8. Compute each key from frame 1.
- **Camera dead-stops on the cut frame.** The edit feels like a jolt. Keep 20–40 % speed into the cut, or use a wipe.
- **Too many ideas per shot.** Reviewers ask for "one idea per shot". Cut moves, not shots.

## Verify before done

1. Show `beat_grid.py` output and the SHOTS.md table, with frames.
2. Show the `KEYS` printout from `camera_move.py` (channels, key counts, modifiers) for each scene.
3. Render the action frames and the first and last handle frame; look at them; confirm framing and that nothing leaves the set.
4. After a retime, render 3 frames with screens and compare with the UI sequence numbers.

## Handover

- `scenes/sNN.blend` (+ numbered copies) with baked or keyed motion and the frame range set.
- `docs/SHOTS.md` with final frame numbers and on-beat actions.
- Optional animatic MP4 at 25 % with music.

## Examples

1. "Sync the cuts of this 60 s product film to the 120 BPM track." Gives a 15-shot grid, cuts every 2 bars, the drop at frame 481, and the table in SHOTS.md.
2. "Add a slow push-in with a little handheld feel to shot 3." Gives an 85 mm push of 30 % over 240 frames with 1.5 mm drift and proofs.
3. "The music changed from 120 to 100 BPM after we built everything." Sets K = 1.2, retimes at pack time, checks screens and moves the SFX cues.
4. "My Python script fails with 'Action has no attribute fcurves' in Blender 5." Switches to the layers/strips/channelbags iteration.

## References

- `references/timing-and-moves.md`: lens and move table, easing, wipes, beat maths, retime details.
- `references/sources.md`: Blender API and release note sources.
- Scripts: `beat_grid.py` (plain Python), `camera_move.py` (Blender). Both tested on Blender 5.3.
