# Sources (checked 2026-12-18)

- Blender 5.0 Python API changes (legacy Action API removed: `action.fcurves`, `action.groups`, `id_root`; channelbag helpers): https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.0/python_api.md
- Action RNA (layers, strips, channelbags, `key_insert`): https://raw.githubusercontent.com/blender/blender/main/source/blender/makesrna/intern/rna_action.cc
- `bpy_extras.anim_utils` (`action_get_channelbag_for_slot`, `action_ensure_channelbag_for_slot`): https://raw.githubusercontent.com/blender/blender/main/scripts/modules/bpy_extras/anim_utils.py
- Scene RNA (render motion blur shutter/position; EEVEE motion blur steps): https://raw.githubusercontent.com/blender/blender/main/source/blender/makesrna/intern/rna_scene.cc
- Blender manual, F-Curve modifiers (Noise): https://docs.blender.org/manual/en/latest/editors/graph_editor/fcurves/modifiers.html
- Blender 5.3 release notes: https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.3/index.md

## Proven on real work
- Beat grids at 100 and 120 BPM, the ×1.2 retime at pack time, parallax wipes and micro-drift come from paid product films (December 2026).
