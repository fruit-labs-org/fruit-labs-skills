# Pipeline, agents and review gates

## 0. Brief
- **Scrape the official product page:** images, colours, materials and specs. Shopify stores serve JSON at `<product-page>.js`. If `curl` gets a 429, fetch the page through a real browser.
- **Write a spec:** duration, aspect ratio, delivery resolution, mood, and the 4–6 features to show. Fewer features read better. A senior reviewer's advice was "look at Apple ads: simple, elegant, one idea per shot".
- **Pick the music first** and read its BPM. Build the shot list on the beat grid:
  - beat = `fps*60/BPM` frames
  - bar = 4 beats
  - cuts land on bar lines
  - the drop lands on the hero reveal

## 1. Shared contract (before any agent starts)
- **`AGENTS.md`:** exact model dimensions, object and collection names, axes, origin, scale, and the folder layout.
- **`docs/SHOTS.md`:** one row per shot. Each row has the global frame range, camera move, title text and SFX cues.
- **`lib/<project>_mats.py`:** shared materials, so all agents' units match.
- **`lib/assemble.py`:** helpers such as `open_world()`, `add_model()`, `set_range(a, b)` (with 8 handle frames each side), `save_scene(name)` (numbered copy plus output path) and material dedupe.
- **`MEMORY.md`:** the current state, so any agent can resume cold.

## 2. Build (parallel agents)
- **Phase A, up to 6 agents:** one per hero model, plus studio/look/benchmark, environment set, and audio + edit prep.
- **Phase B, 4 agents:** two scenes each. Each scene is its own `.blend` on global frame numbers.
- **Every agent:**
  - works headless
  - saves numbered copies
  - renders its own proof stills and looks at them
  - sends heavy proof renders to the second machine, because 6 agents rendering on one laptop overload it
- **Contact checks:** raycast down from the product's lowest points to the surface. The gap must be under 0.5 mm.

## 3. Review gates (stop and get the user's OK)
1. **Storyboard contact sheet:** one frame per shot at 120 px. This is fast.
2. **Real 3D stills at 720p from both machines.** Fix anything that looks CG: plastic materials, floating objects, black glass, flat light.
3. **Stills with titles composited on.** This is where fonts get picked.
4. **Farm render,** only after an explicit "go". Overnight renders run on both machines.
5. **Final master:** play it in the user's chosen player, then deliver.

## 4. Timing references
- Models, studio and 8 scenes with parallel agents: about 30 min.
- Proof sheet for 13 shots at 720p on 2 machines: about 5 min.
- Overnight 4K EEVEE render of 3,465 frames on M1 Max + RTX 3050: about 6 h 40 min.
- 4K ProRes export from 16-bit PNGs over SMB: about 60 min. It's faster from local disk.
