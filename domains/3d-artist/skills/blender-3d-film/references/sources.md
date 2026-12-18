# Sources (checked 2026-12-18)

- Blender 5.3 release notes (current stable, released 2026-11-10): https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.3/index.md
- Blender 5.0 Python API changes (legacy `action.fcurves` removed, layered actions, `BLENDER_EEVEE` engine id): https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.0/python_api.md
- Material RNA (`use_raytrace_refraction`, `surface_render_method` DITHERED/BLENDED, `thickness_mode` SPHERE/SLAB): https://raw.githubusercontent.com/blender/blender/main/source/blender/makesrna/intern/rna_material.cc
- EEVEE 4.2 notes (render method rename): https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/4.2/eevee.md
- AgX view and look names (OCIO config): https://raw.githubusercontent.com/blender/blender/main/release/datafiles/colormanagement/config.ocio
- Cycles `denoising_use_gpu`: https://raw.githubusercontent.com/blender/blender/main/intern/cycles/blender/addon/properties.py
- Flamenco built-in job types and shared storage: https://projects.blender.org/studio/flamenco/raw/branch/main/web/project-website/content/usage/job-types/builtin.md , https://projects.blender.org/studio/flamenco/raw/branch/main/web/project-website/content/usage/shared-storage/_index.md
- Real-ESRGAN (BSD-3) and the ncnn-vulkan build (MIT): https://github.com/xinntao/Real-ESRGAN , https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan
- FFmpeg ProRes encoder (`prores_ks` profiles proxy, lt, standard, hq, 4444, 4444xq): https://ffmpeg.org/ffmpeg-codecs.html
- YouTube recommended upload encoding settings: https://support.google.com/youtube/answer/1722171

## Proven on real work (anonymised)
- Timings, s/frame figures, the retime method, the FLIP settings, the contact tolerances and the review gates come from paid product films made in December 2026 on a 10-core laptop GPU plus a 4 GB RTX 3050 laptop as the second farm worker.
