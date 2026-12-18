# Sources (checked 2026-12-18)

- Flamenco changelog (3.9.3 latest release, 3.10 in development): https://projects.blender.org/studio/flamenco/raw/branch/main/CHANGELOG.md
- Built-in job types (Simple Blender Render settings: frames, chunk_size, render_output_root, add_path_components): https://projects.blender.org/studio/flamenco/raw/branch/main/web/project-website/content/usage/job-types/builtin.md
- Job compiler script: https://projects.blender.org/studio/flamenco/raw/branch/main/internal/manager/job_compilers/scripts/simple_blender_render.js
- Shared storage requirements (NAS-like, no Dropbox/Syncthing, Windows drive letters only): https://projects.blender.org/studio/flamenco/raw/branch/main/web/project-website/content/usage/shared-storage/_index.md
- Shaman (symlinks, `mfsymlinks` on CIFS, off by default on Windows): https://projects.blender.org/studio/flamenco/raw/branch/main/web/project-website/content/usage/shared-storage/shaman.md
- Flamenco two-way variables: https://flamenco.blender.org/usage/variables/multi-platform/
- Cycles `denoising_use_gpu`: https://raw.githubusercontent.com/blender/blender/main/intern/cycles/blender/addon/properties.py
- Blender 5.0 Python API (layered actions used by the retime): https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/release_notes/5.0/python_api.md
- nvidia-smi query options: https://docs.nvidia.com/deploy/nvidia-smi/index.html

Not verified this session: the exact behaviour of worker tags (docs page unavailable); flamenco.blender.org refused automated fetches, so the variables page is linked by its stable path.
