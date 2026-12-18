---
name: multi-machine-compute
description: Spread agent and compute work across a laptop and one or more GPU or worker boxes - capability inventory, deciding what runs where, passwordless SSH job dispatch, shared folders, chunk sizing that accounts for per-batch reload cost, utilisation checks sampled every second, a live ETA board, and keeping risky third-party tools off the main machine. Works for 3D render farms, builds, test shards, transcoding and ML inference. Use when the user says "use both machines", "offload to the GPU box", "render farm", "it's too slow on my laptop", "split the job", or "is the GPU actually busy".
license: MIT
metadata:
  author: Fruit Labs
  domain: agentic
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Multi-machine compute

You get heavy jobs that finish sooner, by sending each part of the job to the machine that does it best. Every worker is measurably busy, and the user's main machine stays usable and safe. The standard: the work split is decided from measured seconds per item, chunk size is chosen with the reload cost included, utilisation is proven from per-second samples across the whole job, and an ETA is visible while it runs. Proven on a laptop plus a consumer-GPU box doing 3D renders, AI upscaling and remote Docker. Measured results: chunk 30 beat chunk 5 by nearly 2×, and moving denoise to the GPU took a frame from 29 s to 18 s at equal quality.

## Intake

1. **Which machines, and what's in each?** Default: build an inventory (step 1) instead of asking. Ask only for the SSH alias if it's missing (for example `gpu-box`).
2. **What is the job's unit?** Default: the natural item (a frame, a test file, a clip, a prompt, a package), and the total count.
3. **What must not happen on the main machine?** Default: no third-party GPU or AI tools installed, no background heavy services, and the laptop stays responsive.
4. **How do files move?** Default: a shared folder (SMB/NFS) mounted on both machines for inputs and outputs, with final assembly on the machine that has the editing or grading tools.
5. **Anything you must not touch on the box?** Default: keep remote desktop access working, and confirm before restarts, security or firewall changes, or anything destructive.

## Output levels

| Level | You produce |
|---|---|
| quick | Inventory + one offloaded job over SSH + a utilisation check |
| standard (default) | Inventory, a placement table, a benchmark per machine, a chunk plan (`chunk_plan.py`), dispatch scripts, utilisation proof, an ETA readout |
| detailed | standard + a shared-folder layout, a live progress page, a retry and resume for failed chunks, remote Docker context |
| expert | detailed + queue-based workers (pull model), per-machine concurrency tuning, thermal and power checks, and a runbook in AGENTS.md |

Audience switch: **beginner** explains SSH and chunking in one line each. **pro** gets the commands and numbers. **client-ready** reports only wall time, cost of time, and the delivery date.

## Workflow

1. **Inventory** (record it in AGENTS.md). For each machine, note:
   - CPU cores, RAM, GPU model and VRAM, free disk, OS and default shell
   - the tools installed (versions), and how to reach it (SSH alias, shared folder path)

   Useful commands:
   - `nvidia-smi --query-gpu=name,memory.total --format=csv` on NVIDIA boxes
   - `sysctl -n hw.ncpu hw.memsize` on macOS
   - `nproc; free -g` on Linux
2. **Make SSH boring.** Use key auth and a host alias in `~/.ssh/config`, and test with `ssh -o BatchMode=yes gpu-box true`. Once keys work, never ask the user for a password. Add `ControlMaster auto`, `ControlPath ~/.ssh/cm-%C` and `ControlPersist 10m` to reuse connections for many short commands, and `ServerAliveInterval 30` for long jobs. Windows OpenSSH quirks are in `references/dispatch.md`.
3. **Benchmark before you split.** Run the same 3–5 items on each machine with final settings, and record seconds per item and setup seconds per chunk (scene or model load, container start, cache warm-up) in `docs/BENCH.md`. Never split on spec sheets.
4. **Decide placement** with a table of job, machine, reason. Rules that held up:
   - GPU work goes to the GPU box: rendering, denoise, upscaling, ML inference.
   - Final assembly, grading and encoding go where the editing tools are. Local encodes use concurrency equal to the core count and hardware encoding. One job at full power beats two at half.
   - **No CPU-only workers next to GPU workers on the same box.** It gained about nothing: they steal CPU and heat from the GPU feeders, and a slow CPU batch can stall the tail of the job.
   - Third-party GPU or AI tools (upscalers and the like) are installed and run **only on the box**, never on the main machine.
   - Heavy CPU tools (speech-to-text and the like) run on demand only, never as background services.
   - Docker can live on the box. Point the laptop at it with `docker context create gpu-box --docker host=ssh://gpu-box`, then `docker context use gpu-box`. Bind mounts must be paths on the box. Reach published ports with `ssh -N -L 5432:localhost:5432 gpu-box`.
5. **Size chunks with the reload cost included:**
   ```bash
   python3 scripts/chunk_plan.py --items 1800 --worker gpu-box:18:60 --worker laptop:35:60 --chunks 5,10,30,60
   ```
   Tiny chunks pay the setup cost again and again. In a real job each batch reloaded the scene for about 1 minute, and chunk 5 nearly doubled total time compared with chunk 30. Huge chunks leave fast workers idle at the tail. Pick the largest chunk within about 5% of the fastest total. Also test the plan without the slowest worker: if dropping it costs little, drop it.
6. **Dispatch.** Workers pull chunks from a queue (a folder of chunk files or a lock-file claim), so a fast worker takes more. Each chunk:
   - writes to `out/<job>/<item>.ext` on the shared folder
   - skips items that already exist, which makes it resumable
   - logs to `logs/<worker>_<chunk>.log`

   Start remote work with `ssh gpu-box '<command>'`, wrapped in `nohup`, `tmux` or a scheduled task so it survives disconnects. Patterns are in `references/dispatch.md`.
7. **Prove the GPU is busy, every second, all job long.** A single `nvidia-smi` snapshot lies.
   ```bash
   ssh gpu-box "nvidia-smi --query-gpu=timestamp,index,utilization.gpu,memory.used,temperature.gpu,power.draw --format=csv,noheader,nounits -l 1" > logs/gpu_samples.csv
   python3 scripts/util_summary.py logs/gpu_samples.csv --busy 60
   ```
   If low-utilisation seconds are more than about 20%, find the stall before adding machines. Common stalls: per-chunk reloads, CPU-side denoise or encode, slow reads from the shared folder.
8. **Show progress with an ETA:**
   - done = count files in `out/`
   - rate = done in the last 5 minutes
   - ETA = remaining ÷ rate, per worker and overall

   A tiny local page or a refreshing terminal line works. Put the ETA in MEMORY.md at each check.
9. **Finish safely.** Verify the output count equals the item count, with no zero-byte files. Then copy finals to the main machine. Archive with copy → checksum-verify → count → only then delete the source, and only after asking.

## Quality bar

- [ ] The inventory and benchmark (s/item and setup s/chunk per machine) are written down before the split
- [ ] Every job has a placement reason, and no third-party GPU/AI tool is installed on the main machine
- [ ] SSH runs non-interactively (`BatchMode=yes` works), and no passwords appear in scripts or logs
- [ ] The chunk size is justified by `chunk_plan.py` output, including the setup cost
- [ ] No CPU-only worker competes with GPU workers on the same box
- [ ] GPU utilisation was sampled every second across the whole job, and the summary is attached
- [ ] Jobs are resumable (existing outputs skipped), and failed chunks are retried at most twice, then reported
- [ ] Output count = item count, with no zero-byte files and checksums on the archive copies
- [ ] No restart, security change or deletion on the box without the user's explicit OK

## Common mistakes

| Mistake | Why it happens | Fix |
|---|---|---|
| Small chunks "for balance" | Intuition from CPU job queues | Per-chunk reload costs dominate. Measure the setup cost and plan with it. |
| Adding CPU workers to "use all cores" | Idle cores look wasteful | They starve GPU feeder threads and stall the tail. Measured net gain was about 0. |
| A single `nvidia-smi` check | It looks busy at that instant | Sample every second for the whole job and summarise. |
| Remote tools missing over SSH on Windows | The SSH session doesn't see the *User* PATH | Put wrapper scripts in a folder on the *Machine* (system) PATH, or call tools by full path. |
| PowerShell quoting breaks commands | Windows OpenSSH's default shell is often PowerShell 5.1 | Keep remote commands simple, call `.cmd` or `.ps1` wrappers on the box, and avoid nested quotes. |
| Docker bind-mounting laptop paths | Remote context, local habit | Bind-mount paths that exist on the box, and sync data via the share. |
| Upscaler or AI tool installed on the laptop "just once" | Convenience | Keep risky tools on the box. The main machine isn't a test bench. |
| Restarting the box mid-job or breaking remote desktop | Fixing something quickly | Confirm first. Preserve existing remote access. |
| Deleting sources right after copying | Disk pressure | Copy, verify checksums, count, then delete only an explicit list. Never delete through symlinks. |

## Verify before done

1. Show `docs/BENCH.md` (s/item and setup s/chunk per machine) and the `chunk_plan.py` table you chose from.
2. Show the `util_summary.py` output for the full job (mean and median utilisation, % of low seconds, longest idle streak).
3. Show the output count against the item count, and that `find out/<job> -size 0` returns nothing.
4. Show the final wall time against the ETA at the start, and explain any gap over 20%.
5. Confirm nothing was installed on the main machine (list what was installed, and where).

## Handover

- `docs/BENCH.md`, a placement table, the chunk plan and dispatch scripts, in the repo
- The AGENTS.md runbook: SSH alias, share paths, how to start, resume and stop a job, and where logs are
- The utilisation summary and final timings
- A MEMORY.md entry: what ran where, open issues (stalls found, tools to move)

## Examples

1. "Render this 1800-frame animation on my laptop and the GPU box." → Benchmark on both, chunk plan (chunk 30 to 60, not 5), GPU denoise, a pull queue on a shared folder, a per-second GPU log, a live ETA, and a frame-count check.
2. "Our test suite takes 40 minutes; split it across two machines." → Per-file timings, shards balanced by measured time (not file count), a setup cost per shard (install, DB start), results merged into one report.
3. "Transcode 300 clips; my laptop is overheating." → Hardware encoders benchmarked on both machines, the box takes the bulk, the laptop runs one encode at full power, and outputs are verified with ffprobe.
4. "Is the GPU even being used during inference?" → A per-second sample over a full run, the summary, the stall found (CPU preprocessing), and a fix proposed.

## References

- `references/dispatch.md`: SSH config, Windows OpenSSH notes, a pull-queue worker pattern, remote Docker, shared folders, a progress/ETA snippet.
- `scripts/queue_worker.sh`: pull-queue worker (`--make` creates chunk files; atomic-mv claims; done/failed folders). Tested with 2 parallel workers, a forced failure and a retry.
- `scripts/chunk_plan.py`: chunk size and ETA simulator. Sample: `examples/chunk_plan.sample.txt`. The numbers there are illustrative inputs, not measurements.
- `scripts/util_summary.py`: per-second GPU sample summary. Sample input: `examples/gpu_samples.sample.csv` (synthetic).
- `references/sources.md`: sources and test notes.
