# Hard-surface modelling methods

## Decision guide
| Situation | Method |
|---|---|
| Wide shots, background products, storyboards | Simple: primitives at exact size + Bevel (angle) + Weighted Normal |
| Hero close-ups, macro edges, reflections running along chamfers | Detailed: support loops (or 2-segment bevel, profile 1.0) + Subdivision 2 |
| Boolean-heavy shapes (vents, grilles, ports) | Booleans on a high-res base, then a Bevel with `harden_normals`; apply and clean before subdivision |
| Hundreds of identical holes (speaker grille) | Geometry Nodes instance on a grid, or a normal map if never closer than ~30 cm |
| Organic shells (earbuds, mice) | Subdivision cage with creases, or a screw/curve profile; no bevel modifier |
| Revolved parts (bottles, crowns, knobs) | Half-profile curve + Screw modifier (64+ steps) + Solidify |
| Web/AR target | Simple method, bake bevel normals into a normal map, under 100k triangles |
| 3D print target | Closed solid shells only; apply all modifiers; check with `3d-print-ready` |

## Bevel sizes that read right (real products)
| Product | Edge bevel |
|---|---|
| Phone frame, watch case | 0.4–1.0 mm, 3–4 segments |
| Buttons, crowns | 0.1–0.3 mm |
| Speaker cabinet, soundbar | 1–3 mm |
| Furniture, appliances | 2–6 mm |
Rule of thumb from the films: 0.5–5 % of the object size. Too small vanishes at 4K; too big looks inflated.

## Topology rules
- Quads on anything subdivided; triangles are fine on flat, non-subdivided faces.
- Support loops at roughly 5–10 % of the face width from the edge; tighter = sharper highlight.
- Weighted Normal modifier (Keep Sharp) after Bevel; Auto Smooth is now a modifier/node in Blender 4.1+, so add "Smooth by Angle" when needed.
- Apply scale before adding Bevel (bevel width is in object space).
- Merge by Distance 0.01 mm after booleans; remove interior faces.

## Measuring from photos
1. Find the official orthographic or near-orthographic image (front, side).
2. Put it as a reference image, scale it so one known dimension (overall height) matches the spec.
3. Read every other feature from that image; note "measured from photo" vs "from spec" in the dimension table.
4. Check perspective: telephoto product shots are close to orthographic; wide phone shots are not, so do not use them.

## Parts and rigging
- Root empty at bottom centre; parts parented to it.
- Store rest transforms as custom properties (`rest_loc`, `rest_rot`) on parts that animate (bracelet links, lids), so scene agents can explode and restore them.
- One material slot per finish; name slots after `lib/mats.py` names so appends dedupe cleanly.
