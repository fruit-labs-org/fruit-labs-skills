# <Film name>: 3D product film (project contract)

Every agent reads this file, `MEMORY.md` and `docs/SHOTS.md` before touching anything.

## Deliverable
- <duration> s, 3840x2160, 30 fps, 16:9 master (ProRes 422 HQ) + 1080p social cut. Aspect/extra cuts: <...>
- Product: <product>, colourways <...>. Specs and on-screen claims come only from the official product page (saved in `reference/`).
- Music: <track>, <BPM> BPM. Beat = fps*60/BPM frames, bar = 4 beats. Cuts land on bar lines.

## Tools
- Blender <5.x>, headless only: `blender -b --python <script>` (or `-b file.blend --python ...`). Never drive an open GUI Blender.
- ffmpeg for grade, overlays and encodes. Headless Chrome for title cards.
- Render farm: Flamenco manager on `<gpu-box>`, workers = this machine + `<gpu-box>`, shared storage mounted at `$FARM` (same path on every machine).

## Folder layout
```
AGENTS.md  MEMORY.md  CLAUDE.md
docs/SHOTS.md            shot list: GLOBAL frame ranges, camera, on-beat actions, titles, SFX
reference/               official images, spec notes, mood frames (read-only)
lib/assemble.py          open_world, add_model, set_range, ease_keys, save_scene, proof
lib/mats.py              shared MAT_* materials (one definition for every agent)
models/build_*.py        one script per model/world -> models/<name>.blend
scenes/build_sNN.py      one script per scene -> scenes/sNN.blend (+ numbered copies sNN_NN.blend)
previews/                proof stills, contact sheets (titled versions in previews/titled/)
render/                  local renders; farm renders land on the share
audio/                   music, SFX, mix script, stems, cue sheet
edit/                    seq/ (linked frames), titles/ (4K transparent PNGs), master exports
```

## Scene contract (do not change without the lead)
- Units: 1 BU = 1 m, real dimensions in mm from the spec sheet. Product stands on Z=0, front faces -Y.
- Names: collections `PRD_<model>`, root empty `PRD_<model>_root`; studio `STU_*`; lights `L_*`; cameras `CAM_*`; materials `MAT_*`.
- Scene is named `Scene`. Frames are GLOBAL film frames; each scene renders first-8 .. last+8 (handles).
- Render: EEVEE, 3840x2160, 32 samples, raytracing on, motion blur 0.5, AgX + "AgX - Medium High Contrast", 16-bit PNG.
  Glass: `use_raytrace_refraction = True`. Lights: `transmission_factor = 0` (save_scene does it).
- Budget: one real 4K frame <= <N> s on the slowest worker, else simplify before the farm.
- Titles are NOT rendered in 3D. They are 4K HTML/CSS overlays in the edit. Leave clean space for them (see SHOTS.md).

## Rules for every agent
- Save a numbered copy after every change (`A.save_scene` does it). Never overwrite the only good file.
- Render your own proof stills (first, middle, last frame of your range) and look at them before reporting.
- Check contact for anything resting on a surface (gap < 0.5 mm, no intersection).
- Only touch your own files. No farm submits, no farm config changes, unless the lead says so.
- Heavy proof renders go to the second machine when this one is loaded.
- Update MEMORY.md (your line under "Log") when you finish: files, frame range, s/frame at 4K, proof paths, weak spots.

## Commands
- World + models: `blender -b --factory-startup --python models/build_world.py` then `models/build_<name>.py`
- Scene: `blender -b --python scenes/build_s01.py` (PROOF=0 skips proofs, PROOF_PCT=25 for quick stills)
- Contact: `blender -b scenes/s01.blend --python <skills>/3d-physics-sim/scripts/check_contact.py -- --subject PRD_<model>_root --frames a,b,c`
- Farm copy: `blender -b scenes/s01.blend --python <skills>/render-farm/scripts/farm_pack.py -- --out $FARM/projects/<film>/s01.blend`
