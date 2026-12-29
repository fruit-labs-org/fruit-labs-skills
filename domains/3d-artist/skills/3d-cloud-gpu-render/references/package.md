# Render package

## Contents
- `scenes/`: packed `.blend` copies (never the working files).
- `setup.sh`: install system libraries, download Blender from an official mirror with a stall limit (`wget -c -T 8 -t 2`), compare the SHA-256 with the published one.
- `render.py` / `farm.py`: a queue of frame chunks, several Blender processes per GPU, skips frames that exist, writes to RAM (`/dev/shm`) only if free RAM covers all frames with margin. RAM is lost on stop, so copy home as you go.
- `run.sh`: one command for upload, setup, shot test, render, checksums, copy back.
- A progress page served on the home computer from data pulled over SSH.

## Commands
Test frames of one shot (arguments are processed in order, so `-o` goes before `-f`):

    blender -b shot.blend -o //test/f_#### -f 1,60,120 -- --cycles-device OPTIX

Full range:

    blender -b shot.blend -o /dev/shm/out/f_#### -s 1 -e 1800 -a -- --cycles-device OPTIX

For Cycles, the script must also enable the GPU in preferences and set `scene.cycles.device = 'GPU'`; turn on GPU denoising (`scene.cycles.denoising_use_gpu`).

## Lessons
- EEVEE in a container needs the graphics capability: add `-e NVIDIA_DRIVER_CAPABILITIES=all` to the template's Docker options before renting.
- Send a script with `ssh host 'bash -s' < job.sh`. A `pkill -f name` written inside the ssh command line also kills that shell. Match full process names.
- Do not send Blender from home; let the machine download it. Keep the `.blend` small, or place it on fast storage before renting.
- Use smaller chunks near the end, or a few workers hold the last frames while the rest idle.
- Get a film home or into storage before starting the next one.
- Keep storage keys in an env file outside the project; never in the package history or in notes.
