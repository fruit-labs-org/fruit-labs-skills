---
name: 3d-physics-sim
description: Adds believable physics to 3D product shots in Blender. Covers contact checks so products rest on surfaces without floating or sinking, Mantaflow FLIP water splashes in slow motion, rigid-body drops and stacks, cloth drapes and reveals, keyed pseudo-physics when a sim is overkill, and baking caches for a render farm. Use it when the user asks for a water splash, waterproof or IP68 shot, liquid, drop or fall, cloth reveal, collision, "it looks like it's floating", contact shadows, or a sim that must bake and render on several machines.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# 3D physics and simulation for product shots

You get physics a viewer believes: the product sits on its surface (checked to fractions of a millimetre), water is a real FLIP simulation and never a displaced plane, and falls and drapes behave with weight. Caches bake once and render the same on every farm machine. Proven on paid work: a slow-motion FLIP splash on a smartwatch (res 160, about 8 min to bake), contact checks across 13 shots (0.01–0.05 mm gaps), and keyed "physical" motion for bracelet links.

## Intake

| Question | Default |
|---|---|
| What happens: rest, splash, drop, collide, drape? | Rest with checked contact in every shot; one hero sim at most per film |
| Slow motion? | Water at time scale 0.2 (5× slow) |
| Real sim or keyed pseudo-physics? | Keyed when the motion must hit exact beats and stay art-directed; a sim when liquid, cloth or many bodies interact |
| Render machine(s)? | Bake on one machine, put the cache on the farm share, render anywhere |
| Quality vs time? | Test bake at res 48–64, hero bake at res 160–200 |

## Output levels

- **quick**: contact check and fixes on every resting shot.
- **standard** (default): contact checks plus one simulation (FLIP, rigid or cloth), baked at hero resolution, with proofs at impact frames.
- **detailed**: standard plus secondary detail (droplets beading on glass, a wet floor with ripples, dust on impact) and SFX cues moved to the real impact frame.
- **expert**: detailed plus a resolution and time study (2 bake resolutions compared), a farm-safe cache layout, and a fallback procedural version.
- **Audience:** `beginner` explains the domain, flow and collider; `pro` gets the settings and bake times; `client-ready` gets the impact stills and a slow-motion preview.

## Workflow

1. **Contact first, everywhere.**
   `blender -b scene.blend --python scripts/check_contact.py -- --subject PRD_x_root --frames 1,120,240`
   It casts rays down from the lowest vertices and skips the subject's own hits.
   - Positive values are a gap; anything over 0.5 mm fails as floating.
   - Negative values are sinking; deeper than 0.05 mm fails as intersecting.
   - Exit code 1 on failure, so it can gate the farm.
   Fix by lowering the product, or by planing a flat seat into a curved surface so the product rests on 3 points.
2. **Balance.** On a dome or rock, tilt the product until its contact points sit under the estimated centre of mass. A product balanced on one point reads as fake.
3. **FLIP water** (`scripts/flip_splash.py`, details in `references/sim-settings.md`):
   `blender -b scene.blend --python scripts/flip_splash.py -- --subject PRD_x_root --cache /abs/cache --start A --hit H --end B --res 64 --bake --save out.blend --render-frames H,H+10 --render-dir previews`
   - The collider is a joined, decimated copy (150k faces or fewer), hidden in render.
   - The domain encloses the product and the thrown water; all borders open; its bottom is 2 mm under the floor.
   - The flow is a "slug" with initial velocity; time scale 0.2.
   - The water material uses IOR 1.333, raytrace refraction and thickness SLAB.
   - Test at res 64, then hero at 160–200. A FLIP slug drops with gravity before impact, so aim above the target.
4. **Rigid body** (drops, stacks):
   - Collision shapes: Convex Hull for products, Mesh for static rough ground, Box or Cylinder where it fits.
   - Use real mass in kg.
   - Substeps 10 → 20–60 for small, fast objects; solver iterations 10 → 20+ for stacks.
   - Friction 0.5–0.8.
   - Bake to keyframes for the farm (Object > Rigid Body > Bake to Keyframes).
5. **Cloth** (reveals, drapes):
   - Quality (steps) 5 → 10–15 for fast moves.
   - Collision distance (`distance_min`) about 1–3 mm at product scale.
   - Self-collision on for folds; pin group for the grab points.
   - Scale must be real, or cloth behaves like silk at 10× size.
6. **Keyed pseudo-physics** when timing beats realism: an exponential drag impulse, conserved spin, a slight sag, a hard contact frame, and a 0.2 mm micro-settle in 2 frames. Then check it with `check_contact.py`.
7. **Bake and farm.**
   - Bake on one machine and put the cache on the share.
   - After packing, set the cache path relative to the farm `.blend`. Packing can rewrite an absolute cache path, so check it in the farm copy.
   - Simulations can't be retimed by scaling keys: rebuild them natively on the final timeline.
8. **Sync sound.** Find the real impact frame in the bake and move the SFX cue there.

## Quality bar

- [ ] `check_contact.py` exit 0 on first, middle and last frame of every resting shot (gap ≤ 0.5 mm, sink ≤ 0.05 mm).
- [ ] No product balanced on a single point; contact points under the centre of mass.
- [ ] Water is a baked FLIP mesh (no displaced planes); cache present for every rendered frame.
- [ ] Water reads as clear liquid (refraction visible, no opaque grey blobs).
- [ ] Impact frame in the bake matches SHOTS.md, or SHOTS.md and SFX are updated to the real frame.
- [ ] Rigid/cloth sims baked; render does not depend on simulating on the worker.
- [ ] Farm copy points to the cache with a path every worker can read.

## Common mistakes

- **Fake water** (a noise-displaced plane). Viewers see it at once. Use FLIP, even at a modest resolution.
- **Flow object outside the domain.** Nothing emits, the bake "finishes" in 0 minutes and the water mesh is empty. Grow the domain to enclose the flow.
- **Closed domain floor.** It gave a noisy thin film on the floor. Open all borders and let water merge into a wet floor material.
- **The hero mesh used as the collider.** Too dense and slow to bake. Use a joined, decimated copy and hide it in render.
- **Sim at the wrong scale.** A 2 m "watch" splashes like a pool. Model at real size, or set the domain's world size.
- **Absolute cache paths after packing** point at a laptop path, so farm frames render without water. Fix the path in the farm copy.
- **Retiming a sim by scaling keys** does nothing to the cache. Re-bake on the new timeline.
- **Contact checked on one frame only.** Animation floats it later. Check the first, middle and last frame.

## Verify before done

1. Show the `CONTACT` lines with exit code 0 for every resting shot.
2. Show the bake log: resolution, minutes, cache file count; render the impact and impact+10 frames and look at them.
3. Show the water vertex count at the render frames (non-zero where water should be).
4. Open the farm copy headless and print the domain cache path; it must exist from the worker's view.

## Handover

- Baked caches on the share, `scenes/sNN.blend` with relative cache paths, `bake_*.py` scripts to re-bake.
- Contact report per shot, impact frame list for the sound mix.

## Examples

1. "The watch looks like it's floating on the rock." Runs the contact check (2.1 mm gap), planes a seat into the rock, tilts the watch 7.5° onto its contact row, and rechecks (0.05 mm).
2. "Add an IP68 water splash hitting the watch in slow motion." FLIP at time scale 0.2, test bake at res 64, hero at 160 (about 8 min), impact frame reported for the SFX.
3. "Drop the earbuds into the case with a bounce." Rigid body convex hulls, real mass, 30 substeps, baked to keys, contact check at rest.
4. "Silk cloth slides off the product for the reveal." Cloth with pinned corner, quality 12, self-collision, collision distance 2 mm, baked.

## References

- `references/sim-settings.md`: FLIP, rigid body, cloth settings and timings; farm cache layout.
- `references/sources.md`: Blender sources.
- Scripts (tested on Blender 5.3): `check_contact.py`, `flip_splash.py`.
