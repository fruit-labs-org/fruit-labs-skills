# Simulation settings and timings

## Mantaflow FLIP (liquid)
| Setting | Value | Why |
|---|---|---|
| Domain type | LIQUID | FLIP |
| `resolution_max` | test 48–64; hero 160–200 | 112 baked in 6.3 min, 160 in 7.9 min (150 frames, laptop CPU); 200 roughly doubles it |
| `time_scale` | 0.2 for 5× slow motion | slow-mo hero splash |
| `use_mesh` / `mesh_scale` | True / 2 | smooth surface |
| `mesh_smoothen_pos/neg` | 2 / 2 | removes grid stepping |
| `mesh_concave_upper/lower` | 3.5 / 0.4 | thin sheets survive |
| `use_speed_vectors` | True | motion blur on water |
| `cache_type` | ALL | bake once |
| Borders | all open | closed floor gave a noisy film |
| `cache_frame_start/end` | set END first | start is clamped to the current end |
| Flow | GEOMETRY, MESH source, initial velocity | a thrown "slug", elongated 1.7× along travel |
| Effector | COLLISION, decimated joined copy ≤150k faces | speed; hidden in render |
| Water material | IOR 1.333, transmission 1, roughness 0.02, raytrace refraction, thickness SLAB | SPHERE rendered opaque grey |
Domain must contain the flow object at the start frame. Gravity bends the path: a 1.7 m/s throw at time scale 0.2 drops noticeably over 10 frames, so aim above the target.

Droplets beading on glass (detail pass): scatter 40–80 small glass beads by ray-casting onto the cover glass; keyed ballistic droplets (a few hundred) for spray beyond the FLIP resolution.

## Rigid body (defaults → product values)
| Setting | Default | Product shots |
|---|---|---|
| World `substeps_per_frame` | 10 | 20–60 for small fast objects |
| World `solver_iterations` | 10 | 20–50 for stacks |
| `collision_shape` | CONVEX_HULL | Convex Hull (products), MESH (static ground), primitives when they fit |
| `collision_margin` (with `use_margin`) | 0.04 (off) | 0.0005–0.002 m at product scale, else visible gaps |
| `friction` | 0.5 | 0.5–0.8 |
| `restitution` | 0 | 0–0.2 (products barely bounce) |
| damping lin/ang | 0.04 / 0.1 | keep; raise if jittering at rest |
Bake to keyframes before farm submit.

## Cloth
| Setting | Value |
|---|---|
| `quality` (steps/frame) | 5 default; 10–15 for fast reveals |
| Collision `distance_min` | 1–3 mm at product scale |
| `collision_quality` | 2–4 for thin products |
| Self collision | on for folds; `self_distance_min` ~1 mm |
| Pin group | grab corner(s), animated by an empty/hook |
Blender 5.2 added experimental XPBD cloth/hair on Geometry Nodes; the classic cloth modifier above is what was verified here.

## Keyed pseudo-physics (art-directed)
- Exponential drag impulse: x(t) = x0 + v0·τ·(1 − e^(−t/τ)), τ ≈ 9 frames.
- Spin conserved from impulse/size; tiny low-gravity sag (1–2 mm); pull back with x = u² over 6 frames; hard contact on the beat frame; micro-settle 0.2 mm then 0.06 mm.
- Bake per frame; check contact/interpenetration with BVH after.

## Farm cache layout
- Cache folder on the share: `$FARM/projects/<film>/cache_sNN/`; symlink it next to the scene locally (`scenes/cache_sNN`) and set the domain to `//cache_sNN`.
- After making the farm copy, re-set the cache path relative to the farm `.blend` (save-as can rewrite it) and print it to confirm.
