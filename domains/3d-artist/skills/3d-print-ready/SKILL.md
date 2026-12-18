---
name: 3d-print-ready
description: Makes a 3D model printable and delivers a checked STL or 3MF. Runs a Blender headless check for watertight mesh, flipped normals, self-intersections, thin walls, overhangs and size in mm, then exports. Use when the user asks to make a model 3D-printable, fix a non-manifold mesh, prepare an STL or 3MF, check wall thickness, or says 'will this print?' for FDM or resin printers or a print service.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# 3D print-ready export

You get one watertight, correctly scaled STL or 3MF per part, with a written check report. The standard: closed manifold mesh, real-world millimetre scale, walls above the process minimum, and the orientation and support notes a slicer user needs.

## Intake

| Question | Default |
|---|---|
| Process: FDM, resin or a print service? | FDM, 0.4 mm nozzle |
| Final size in mm (longest side)? | Keep the modelled size; ask only if unitless |
| Material and stress (display vs functional)? | Display piece, PLA/resin |
| Multi-part or one piece? | One piece per file |
| Format? | 3MF for slicers (keeps mm unit), STL when the service requires it |

## Output levels

## Output levels

- **quick**: pass/fail from the check, with the three worst problems.
- **standard** (default): check, fix the mesh, export STL or 3MF, report.
- **detailed**: standard plus an orientation, support and layer-height recommendation and a split plan for oversize parts.
- **expert**: detailed plus a tolerance test coupon plan for fits, hollowing with drain holes for resin, and a slicer-profile hand-off.
- **Audience:** `beginner` gets plain-language steps; `pro` gets settings and numbers; `client-ready` gets a short summary with preview images and the delivery files.

## Workflow

1. Apply scale and modifiers on a copy of the part. Set the scene unit to millimetres or metres consistently.
2. Run the check (Blender headless, any version with the STL exporter):
   `blender -b model.blend --python scripts/print_check.py -- --object PART --min-wall-mm 1.2 --overhang-deg 45 --scale-to-mm --stl /path/out/part.stl --3mf /path/out/part.3mf`
3. Read the report lines: `DIMS`, `WATERTIGHT`, `VOLUME`, `SELF_INTERSECTIONS`, `THIN_WALLS`, `OVERHANG`. Exit code 1 means not printable yet.
4. Fix in this order: open edges and non-manifold geometry (merge by distance, fill holes), flipped normals (recalculate outside), self-intersections (boolean union or remove inner shells), then thin walls (thicken or solidify).
5. Re-run until `PRINT_CHECK PASS`. Open the file in the target slicer and compare its dimensions to `DIMS`.
6. Choose orientation: largest flat face on the bed, fewest overhangs over the threshold, layer lines away from stress.

## Quality bar

- [ ] Watertight: 0 non-manifold edges, 0 open edges, 0 loose geometry.
- [ ] Normals point outward (positive volume).
- [ ] 0 self-intersecting triangle pairs.
- [ ] Walls at or above the process minimum (FDM: multiples of nozzle width, e.g. 1.2 mm for 0.4 mm; resin: follow the printer vendor's minimum, often 0.4 mm or more).
- [ ] Moving-part clearance 0.5 mm or more unless a coupon test says otherwise.
- [ ] Dimensions in the slicer match the brief within 0.1 mm.
- [ ] Overhangs steeper than 45 degrees are listed with a support or reorient decision.

## Common mistakes

- **Exporting in metres as unitless STL.** Slicers read it as millimetres, so the part is 1000x too small. Use `--scale-to-mm` and check the slicer size.
- **Thin walls pass the mesh check but fail printing.** Fine detail below the nozzle width is dropped. Measure walls, not just topology.
- **Boolean leftovers.** Inner duplicate shells pass "watertight" but print as solid blobs. Check self-intersections.
- **Subdivision on at export.** Triangle counts explode. Apply sensible modifiers; keep STL under what the slicer handles.
- **Trusting one slicer.** Print services run their own repair; always give them the checked file and the intended size.

## Verify before done

1. Show the full `print_check.py` output ending in `PRINT_CHECK PASS`.
2. Show the slicer or viewer dimensions next to `DIMS`.
3. List overhang and wall warnings you accepted, with the reason.

## Handover

- `part.stl` and/or `part.3mf`, the check report, orientation/support notes, and the editable `.blend` untouched.

## Examples

1. "Is this model ready for my resin printer? Fix it and export STL." Runs the check, repairs, exports, reports walls and drain-hole advice.
2. "Make a 3MF of the logo plaque, 80 mm wide." Scales to 80 mm, checks, writes 3MF in millimetres.
3. "The slicer says non-manifold edges." Finds open edges and self-intersections, fixes, re-checks.
4. "Prepare these 4 parts for a print service." Batch checks each part and returns one report with sizes.

## References

- `references/sources.md`: vendor wall-thickness guidance, 3MF spec, Blender exporter docs.
- `scripts/print_check.py`: tested on a primitive cube in Blender (check, STL and minimal 3MF export). The 3MF carries geometry and unit only; no colours or print settings.
