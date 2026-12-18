# Running and measuring GPU jobs on the box

## Division of labour (proven)
| Work | Where | Why |
|---|---|---|
| Editing, grading, final encode, anything interactive | laptop | screen, colour-managed display, hardware encoders |
| Renders, AI upscaling/inference, Docker services, batch transcodes | GPU box | GPU, keeps laptop cool and disk free |
| Third-party/unknown AI tools | GPU box only | blast radius: never risk the main machine |
| Heavy CPU tools (speech-to-text) | on demand only | never leave them as background services |

## Launch patterns
- Windows native: `ssh gpu-box "start /b C:\tools\bin\job.cmd > C:\jobs\job1.log 2>&1"` (cmd shell) or a Scheduled Task for jobs that must survive logoff.
- Inside WSL: `ssh gpu-box "wsl -d Ubuntu -- bash -lc 'cd ~/jobs && nohup ./run.sh > run.log 2>&1 &'"`, or `tmux new -d -s job './run.sh'`.
- Always write a log and a "done" marker file; poll them, don't keep an interactive session open.

## Measure, don't guess
- `scripts/gpu_watch.sh gpu-box <seconds> job.csv`: one SSH connection streaming `nvidia-smi --query-gpu=timestamp,utilization.gpu,memory.used,memory.total,temperature.gpu,power.draw --format=csv,noheader,nounits -l 1`.
- Read the summary: average utilisation, share of time ≥ 80 %, share idle < 10 %, peak memory vs total, peak temperature.
- Low average: data loading (CPU/disk), CPU fallback (missing CUDA build, wrong device), tiny batches, scene reload per batch, VRAM spill. A 4 GB card fills fast: watch `memory.used` near total.
- Real numbers from production renders on a consumer GPU box:
  - chunk size 30 frames instead of 5: each batch reloaded the scene (~1 min), chunk 5 nearly doubled wall time;
  - CPU-only workers alongside GPU workers: net gain ≈ 0; they took CPU/thermal headroom from GPU workers and one slow CPU batch stalled the end of the job;
  - denoising on GPU instead of CPU: 29 s → 18 s per frame at equal quality.
- On the laptop for local renders: concurrency = core count with hardware encoding; one job at full power beats two at half.

## Progress and ETA
Count finished outputs (frames/files) every N seconds: `done/total`, rate over the last 5 minutes, ETA = remaining / rate. Show it in a small local page or terminal line; a job without visible progress gets restarted by impatient humans.

## Safety
- Confirm before restarting the box, changing drivers, or killing someone else's job.
- Don't run several GPU jobs on a small-VRAM card at once; they thrash.
