# Sources (checked 2026-12-18)

- nvidia-smi: `--query-gpu`, `--format=csv[,noheader,nounits]`, `-l SEC` / `-lms`. Field names should be confirmed with `--help-query-gpu`. https://docs.nvidia.com/deploy/nvidia-smi/index.html
- OpenSSH `ssh_config`: `ControlMaster`, `ControlPath`, `ControlPersist`, `ServerAliveInterval`, `BatchMode`. https://man.openbsd.org/ssh_config
- Docker contexts over SSH (`docker context create --docker host=ssh://...`). https://docs.docker.com/engine/manage-resources/contexts/
- Proven practice (anonymised), all measured on real jobs:
  - laptop (10 cores, 32 GB) + Windows box with a consumer GPU (4 GB VRAM), connected by key-auth SSH
  - chunk 30 vs 5 with about a 1 min reload per batch: chunk 5 nearly doubled the time
  - no CPU-only workers next to GPU workers: net gain about 0, and they stalled the tail
  - GPU denoise took a frame from 29 s to 18 s at equal quality
  - Docker moved to WSL 2 on the box with a remote context, because the laptop disk was nearly full
  - PowerShell 5.1 as the default SSH shell; SSH sessions didn't see the User PATH
  - risky AI tools kept on the box only

## Not verified here
- The exact `.wslconfig` key names for idle timeouts. Check Microsoft's WSL configuration docs before writing them.
- Docker's context docs URL was not re-fetched on 2026-12-18. The commands match the proven setup.

## How the scripts were tested (Python 3.9, macOS)
- `chunk_plan.py`: 300 items with 2 workers (18 s and 35 s per item, 60 s setup) and with 1 worker. The output is in `examples/chunk_plan.sample.txt`. A bad `--worker` spec exits 2 with a message. These are illustrative inputs, not measurements.
- `util_summary.py`: 300 synthetic per-second samples with periodic 12 s dips: mean 85%, 12% low, exit 0. A 40-sample excerpt: 30% low, flagged underused, exit 1. No real GPU box was available to this test run.
