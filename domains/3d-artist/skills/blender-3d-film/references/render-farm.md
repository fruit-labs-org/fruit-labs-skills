# Two-machine render farm (Flamenco)

## Setup that worked
- **Flamenco 3.x manager** on the Windows GPU box, with one GPU worker on each machine:
  - a Mac (M1 Max)
  - a Windows laptop (RTX 3050)
- **Shared storage:**
  - an SMB share on the Windows box, mounted on the Mac at the same logical path (for example `/Volumes/RenderFarm`)
  - with `projects/`, `render/` and `archive/` folders
- **Job type `simple-blender-render`**, scene `Scene`, PNG output to `render/<name>/<timestamp>/######`.
- **No CPU-only workers.** They fight the GPU workers for CPU and heat, gain about 0, and a 30-frame CPU chunk can stall the end of a job.
- **Chunk size 20–30.** Each chunk reloads the scene (about 1 min for heavy scenes), so chunk 5 nearly doubles the render time.

## Submitting
1. Make a self-contained copy:
   `blender -b scene.blend --python scripts/farm_pack.py -- --out $FARM/projects/<p>/<name>.blend [--retime 1.2 --end 3240]`
2. Submit with the Flamenco API or a CLI wrapper, with frames `a-b` and chunk 20–30.
3. Watch it. Serve a small local progress page that counts frames per shot and shows an ETA, and cache the counts, because globbing an SMB share is slow.
4. Check that both GPUs are busy, for example with `ssh gpu-box nvidia-smi --query-gpu=utilization.gpu --format=csv` every second.

## Overnight checklist
- Keep the Mac awake: `caffeinate -dimsu -t 43200 &`.
- Queue every shot before you sleep. An auto-submit loop must re-add a shot whose packing failed.
- Expect the RTX 3050 at about 85 °C and 100 %. That's fine.
- In the morning: count frames per shot, look at 2–3 frames per shot, and check that no file is under 1 MB.

## After a reboot
Nothing on the farm auto-starts, by design. Start the manager and the workers again before submitting.
