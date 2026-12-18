# Dispatch patterns

## SSH config (on the main machine)
```
Host gpu-box
  HostName <box-hostname-or-lan-name>
  User <user>
  IdentityFile ~/.ssh/id_ed25519
  BatchMode yes            # never hang on a password prompt in scripts
  ControlMaster auto       # reuse one connection for many short commands
  ControlPath ~/.ssh/cm-%C
  ControlPersist 10m
  ServerAliveInterval 30   # keep long jobs' sessions alive
```
Test with `ssh gpu-box true && echo ok`. If it prompts, the key isn't set up: fix that once, then never ask for passwords again.

## Windows box notes (OpenSSH Server)
- The default SSH shell is often Windows PowerShell 5.1. Keep remote commands short, and put the logic in `.ps1` or `.cmd` scripts on the box.
- Observed: SSH sessions didn't see entries from the **User** PATH. Put wrapper scripts in a folder on the **Machine** (system) PATH, or call them by full path.
- To survive disconnects, start long jobs as a scheduled task, or run them inside WSL with `nohup` or `tmux`.
- Docker in WSL 2 on the box: enable systemd in WSL and install the engine and compose plugin there. Set the WSL idle timeouts in `.wslconfig` so the VM isn't stopped while idle; check the WSL docs for the current key names. Add a `docker.cmd` wrapper on the Machine PATH that runs `wsl -d <distro> -u root -- docker %*`. Then on the laptop:
  ```bash
  docker context create gpu-box --docker host=ssh://gpu-box
  docker context use gpu-box          # plain docker / docker compose now run on the box
  ssh -N -L 5432:localhost:5432 gpu-box   # reach a published port locally
  ```
  Bind mounts must be paths inside the box (WSL), not laptop paths. Ask before migrating existing containers or volumes.
- Preserve existing Remote Desktop access. Confirm before reboots, firewall, security or driver changes.

## Pull-queue worker (`scripts/queue_worker.sh`, runs on each worker)
```bash
scripts/queue_worker.sh --make /share/job1/queue 1 1800 30           # 60 chunk files in todo/
ssh gpu-box 'nohup /share/job1/queue_worker.sh gpu-box /share/job1/queue "render.sh {s} {e}" > /share/job1/gpu-box.log 2>&1 &'
scripts/queue_worker.sh laptop /share/job1/queue 'render.sh {s} {e}'   # optional second worker
mv /share/job1/queue/failed/* /share/job1/queue/todo/                  # retry failed chunks (max 2x)
```
Tested: 2 workers in parallel on 100 items in 4 chunks. One chunk was forced to fail; after re-queueing it, the retry finished it and the output count was 100. Paths are illustrative.
- `mv` within one filesystem is atomic, so it works as the claim. On SMB shares, test it first. If claims collide, give each worker a static list instead.
- The job command must **skip items whose output already exists**. Then re-queuing a failed chunk is safe.
- Retry `failed/` at most twice by moving chunks back to `todo/`. After that, report them.

## Chunk sizing rules of thumb
- Setup cost per chunk ≥ 10% of the chunk's work time means the chunk is too small.
- The last chunk on the slowest worker sets the tail. Order chunks so the heaviest items go first.
- Re-run `chunk_plan.py` with measured numbers. Measured example: about 60 s scene reload per batch, so chunk 5 nearly doubled the total compared with chunk 30.

## Utilisation sampling
```bash
ssh gpu-box "nvidia-smi --query-gpu=timestamp,index,utilization.gpu,memory.used,temperature.gpu,power.draw --format=csv,noheader,nounits -l 1" > logs/gpu_samples.csv &
# ... job runs ...
kill %1; python3 scripts/util_summary.py logs/gpu_samples.csv
```
Confirm the field names with `nvidia-smi --help-query-gpu` on the box. For Apple silicon, `sudo powermetrics --samplers gpu_power -i 1000` gives per-second GPU activity. It needs sudo, so ask first.

## Progress and ETA (any shell)
```bash
total=1800; out=/path/to/share/out/job1
while sleep 30; do
  done_n=$(find "$out" -type f -size +0 | wc -l | tr -d ' ')
  echo "$(date +%T) $done_n/$total"
done | awk -v T=1800 '{split($2,a,"/"); n=a[1]; t=$1; if (p!="") {r=(n-pn)/30; if (r>0) printf "%s %d/%d  %.2f items/s  ETA %d min\n", t, n, T, r, (T-n)/r/60} pn=n; p=t}'
```
For a page instead, write the same numbers to `progress.json` every 30 s and serve a tiny static HTML file locally.

## Shared folder layout
```
/share/<job>/
  in/        inputs (read-only for workers)
  queue/     todo/ doing/ done/ failed/
  out/       outputs named by global item number (0001.png ...)
  logs/      per-worker logs, gpu_samples.csv
```
Final assembly and encode run on the main machine from `out/`. Archive with copy → checksum → count → delete only an explicit list, after asking.
