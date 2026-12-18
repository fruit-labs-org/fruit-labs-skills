---
name: render-farm
description: Runs a small Blender render farm with Flamenco across a Mac and a Windows NVIDIA GPU machine on shared storage. Covers self-contained farm copies (pack, make local, relative paths), retiming at pack time, chunk sizes of 20–30, GPU-only workers, Cycles GPU denoise, checking that both GPUs are really busy, overnight runs, frame-count QC and recovery after reboots. Use it when the user asks to render on the farm, distribute a render over two computers, speed up a long Blender render, set up Flamenco, submit or monitor a render job, or check overnight frames.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Render farm (Flamenco, Mac + Windows GPU)

You get long renders finished on every available GPU, with nothing missing and nothing rendered twice. Each job is a self-contained farm copy that renders the same on any worker. It is submitted in sensible chunks, watched with a live ETA, and checked frame by frame in the morning. Proven on paid films: an overnight 4K EEVEE run of 3,465 frames (about 6 h 40 min on a laptop Apple GPU plus a 4 GB RTX 3050 laptop), and Cycles 1440p jobs where GPU denoise took a worker from 29 to 18 s per frame.

## Intake

| Question | Default |
|---|---|
| Machines and GPUs? | Two workers: the main Mac (Metal) and a Windows box (NVIDIA, CUDA/OptiX) |
| Shared storage path on each machine? | An SMB share on the GPU box, mounted at the same logical path on the Mac (`$FARM`), with `projects/`, `render/`, `archive/` |
| Engine and resolution? | EEVEE 4K 32 spp for films; Cycles 1440p 48 spp + GPU denoise for jewellery |
| Deadline? | Overnight: queue everything before sleep, QC in the morning |
| Retime needed (music BPM changed)? | No; if yes, K = old BPM / new BPM at pack time |

## Output levels

- **quick**: pack and submit one scene, chunk 25, and report the job ID and output path.
- **standard** (default): pack and submit every shot, check that both GPUs are busy, give a live ETA, and run the morning frame-count QC.
- **detailed**: standard plus a per-machine s/frame benchmark, chunk tuning, an auto-submit loop for shots that become ready later, and a local progress page.
- **expert**: detailed plus farm setup from scratch (manager, workers, two-way path variables, shared storage), a rebuild runbook, and an archive and cleanup plan.
- **Audience:** `beginner` explains manager, worker and chunk; `pro` gets job IDs, rates and ETAs; `client-ready` gets one line with the finish time.

## Workflow

1. **Preflight** (each item cost hours once):
   - The share is mounted at the same path on every machine. On Windows, Flamenco needs a drive letter, not a UNC path.
   - The manager and both workers are running. Nothing auto-starts after a reboot, by design.
   - GPU workers only. No CPU-only workers: they fought the GPU workers for CPU and heat, gained about 0, and a 30-frame CPU chunk stalled the end of a job.
   - Cycles: `scene.cycles.denoising_use_gpu = True`. EEVEE: raytracing and motion blur as approved.
2. **Benchmark** one real frame per machine, at final settings, from the farm copy. Record the s/frame in the project's AGENTS.md. EEVEE's VRAM peak on a 4 GB card was 3.5 GB at 4K; set the shadow pool to 256 MB if it runs out.
3. **Make a self-contained farm copy:**
   `blender -b scenes/s03.blend --python scripts/farm_pack.py -- --out $FARM/projects/<film>/s03.blend [--retime 1.2 --end 3240] [--seq-dir $FARM/projects/<film>/ui]`
   - Makes libraries local, packs files (fonts too) and makes paths relative.
   - `--retime` scales keyframes and handles. It never uses `frame_map`.
   - Points image sequences at the share.
   - Fails (exit 2) on anything left external, and checks that the scene is named `Scene`.
4. **Submit** a Simple Blender Render job: frames `first-last`, chunk 20–30, output `render/<name>/`. Each chunk reloads the scene (about 1 min for heavy scenes), so chunk 5 nearly doubled the total time. Use chunk 20 for short shots, 30 for long ones.
5. **Watch:**
   - `scripts/gpu_watch.sh 60 gpu-box` samples nvidia-smi every second across whole frames. A single sample lies.
   - Expect a laptop RTX at 100 % and about 85 °C; that is fine.
   - Serve a small progress page with frames per shot and an ETA. Cache the counts, because globbing SMB is slow.
6. **Overnight:**
   - `caffeinate -dimsu -t 43200 &` on the Mac.
   - Queue every shot before sleeping. An auto-submit loop must re-add a shot whose packing failed.
7. **Morning QC:**
   - `python3 scripts/count_frames.py $FARM/render --shots shots.csv --min-kb 1024` reports missing and small frames per shot (exit 1 if any).
   - Look at 2–3 frames per shot.
   - Re-submit only the missing ranges.
8. **Collect:** link or copy the newest timestamp folder per shot into the edit sequence. Export the master from local frames: SMB reads of 16-bit 4K PNGs run at about 1 fps.

## Quality bar

- [ ] Farm copy opens with no missing files (`farm_pack.py` printed `FARM COPY OK`, exit 0).
- [ ] Scene named `Scene`; frame range = shot ± handles; output path on the share.
- [ ] Chunk size 20–30; no CPU-only workers registered.
- [ ] Both GPUs above 90 % average over a whole frame (gpu_watch summary).
- [ ] Cycles jobs have GPU denoise on.
- [ ] Morning QC: 0 missing, 0 frames under the size floor, frame count = expected for every shot.
- [ ] 2–3 frames per shot inspected visually (no black frames, missing textures, magenta screens).

## Common mistakes

- **The wrong scene rendered.** The job renders the scene named `Scene`. Rename it before packing.
- **Missing fonts or textures on the Windows worker.** Pack everything (`pack_all` packs fonts too) and make libraries local.
- **Magenta screens after a retime.** `frame_map_old/new` remapped the image-sequence lookups. Retime keys instead, and set `frame_duration`, `frame_start` and `offset` on every image user.
- **Sim cache path pointing at the laptop.** Save-as rewrote it to an absolute path. Fix it in the farm copy and print it to confirm.
- **Chunk 5 "for faster feedback".** Scene reloads double the job time. Use 20–30, and use a separate small proof job for feedback.
- **Six agents' proof renders on the main machine.** Load went over 100. Send proofs to the second machine through a separate proof folder on the share.
- **Assuming a worker is busy** because the job is "active". Sample the GPU every second.
- **Nothing happens after a reboot.** The manager and workers don't auto-start. Start them before submitting.

## Verify before done

1. Show `FARM COPY OK` for each pack and the submitted job IDs with frame ranges and chunk size.
2. Show a `gpu_watch.sh` summary for each GPU machine during the job.
3. Show `count_frames.py` output with exit 0 after the render.
4. Show 2–3 frames per shot (contact sheet) to the user.

## Handover

- Frames on the share at `render/<shot>/<timestamp>/######.png`, the QC report, the s/frame table per machine.
- Farm copies in `projects/<film>/` (re-renderable), the job list, and notes for re-renders.

## Examples

1. "Render shots 1–13 on the farm tonight, both machines." Packs 13 copies, submits with chunk 30, checks both GPUs, gives an ETA (about 10 frames/min combined), and keeps the Mac awake.
2. "Why is the farm slow? The Windows GPU seems idle." Samples nvidia-smi every second, finds CPU denoise idling the GPU 14 s per frame, and turns on GPU denoise (29 → 18 s/frame).
3. "Some frames are black in shot 7." Runs count_frames (12 small files), re-submits those ranges, and inspects them.
4. "Set up Flamenco on my Mac and Windows laptop." Manager on the GPU box, shared storage with a drive letter on Windows, two-way path variables, GPU workers only, and a test job.

## References

- `references/flamenco-setup.md`: setup, storage, variables, job settings, measured rates.
- `references/sources.md`: Flamenco and Blender sources.
- Scripts: `farm_pack.py` (Blender), `count_frames.py`, `gpu_watch.sh`. Tested: pack and retime on Blender 5.3; count_frames on a synthetic render tree; gpu_watch in local mode (the SSH mode needs an NVIDIA host).
