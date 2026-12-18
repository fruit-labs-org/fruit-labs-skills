# Sources (checked 2026-12-18)

- Material RNA (`use_raytrace_refraction` "Raytrace Transmission", `surface_render_method` DITHERED/BLENDED, `thickness_mode` SPHERE/SLAB): https://raw.githubusercontent.com/blender/blender/main/source/blender/makesrna/intern/rna_material.cc
- EEVEE in 4.2 (render method rename, raytracing): https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/4.2/eevee.md
- Scene RNA (`scene.eevee.use_raytracing`, `ray_tracing_method`, `taa_render_samples`): https://raw.githubusercontent.com/blender/blender/main/source/blender/makesrna/intern/rna_scene.cc
- AgX view and looks (OCIO config): https://raw.githubusercontent.com/blender/blender/main/release/datafiles/colormanagement/config.ocio
- Cycles `denoising_use_gpu`, `denoiser` OPENIMAGEDENOISE/OPTIX: https://raw.githubusercontent.com/blender/blender/main/intern/cycles/blender/addon/properties.py
- Blender manual, Principled BSDF: https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html
- Blender manual, object visibility (ray visibility): https://docs.blender.org/manual/en/latest/scene_layout/object/properties/visibility.html

## Proven on real work
- Rig values, strip trick, transmission_factor fix, SLAB water, floor backlight pitfall and timings come from paid product films (December 2026).
