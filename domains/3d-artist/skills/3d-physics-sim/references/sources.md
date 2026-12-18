# Sources (checked 2026-12-18)

- Rigid body RNA (substeps 10, solver iterations 10, margin 0.04 with `use_margin`, friction 0.5, restitution 0, damping 0.04/0.1, shapes): https://raw.githubusercontent.com/blender/blender/main/source/blender/makesrna/intern/rna_rigidbody.cc
- Cloth RNA (`quality`, `collision_quality`, `distance_min`, self collision): https://raw.githubusercontent.com/blender/blender/main/source/blender/makesrna/intern/rna_cloth.cc
- Mantaflow still bundled (extern/mantaflow): https://github.com/blender/blender/tree/main/extern
- Blender 5.2 physics notes (experimental XPBD cloth/hair): https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.2/physics.md
- Material `thickness_mode` SPHERE/SLAB: https://raw.githubusercontent.com/blender/blender/main/source/blender/makesrna/intern/rna_material.cc
- Blender manual, Fluid simulation: https://docs.blender.org/manual/en/latest/physics/fluid/index.html
- Blender manual, Rigid body: https://docs.blender.org/manual/en/latest/physics/rigid_body/index.html
- Blender manual, Cloth: https://docs.blender.org/manual/en/latest/physics/cloth/index.html

## Proven on real work
- FLIP settings/timings, open borders, SLAB, contact tolerances, balance tilt and keyed link physics come from a paid smartwatch film (December 2026). Rigid body and cloth values are researched defaults plus standard practice (starter-level within this skill).
