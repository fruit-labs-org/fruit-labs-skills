# Template: Blender product-film project

A ready folder for a 3D product film made by one lead agent plus parallel scene agents, driving Blender headlessly.
It is the layout and contract used on real 60-110 s 4K films.

## Use it
1. Copy this folder to `/path/to/projects/<film>` and fill the `<...>` fields in `AGENTS.md`, `MEMORY.md` and `docs/SHOTS.md`.
2. Build and prove the pipeline before any real modelling (about 1 minute):
   ```bash
   blender -b --factory-startup --python models/build_world.py
   blender -b --factory-startup --python models/build_hero.py
   PROOF_PCT=25 blender -b --python scenes/build_s01.py      # -> scenes/s01.blend, s01_01.blend, previews/s01_f*.png
   ```
3. Replace `models/build_hero.py` with the real product, `build_world.py` with the real set, and copy `scenes/build_s01.py` per shot.

## Skills to install at project level
Install these from `domains/3d-artist/skills/` into the project's skills folder (for Claude Code: `.claude/skills/`),
so every agent working in this folder gets them:
- **blender-3d-film**: the end-to-end pipeline, review gates, edit and delivery (always)
- **3d-product-model**: real-dimension hard-surface models (model agents)
- **3d-animation**: beat grid, camera moves, Blender 5 layered actions (scene agents)
- **3d-lighting-materials**: studio look, AgX, glass in EEVEE (look agent)
- **3d-physics-sim**: contact checks, FLIP water, rigid body, cloth (when the film has physics)
- **render-farm**: packing, chunking, two-machine Flamenco (lead, before the farm)
- **ai-upscale-4k**: only if rendering below 4K

## Layout
```
AGENTS.md MEMORY.md CLAUDE.md README.md
docs/SHOTS.md          lib/assemble.py lib/mats.py
models/build_world.py  models/build_hero.py      scenes/build_s01.py
reference/ previews/ render/ audio/ edit/titles/
```
`.blend` files, renders and audio are build outputs: keep them out of git (large), archive them with the project.
