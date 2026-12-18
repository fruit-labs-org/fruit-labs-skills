---
name: two-machine-workstation
description: Sets up and runs a two-machine workstation - a main laptop plus a Windows GPU box on the same network - with passwordless ed25519 SSH (including the Windows OpenSSH administrators_authorized_keys gotcha), a host alias, a shared SMB folder, Docker inside WSL 2 on the box driven from the laptop with a docker context over SSH, port tunnels, remote GPU jobs, and proof that the GPU is really busy. Use when the user says "use my gaming PC as a GPU server", "SSH into my Windows box", "run this on the other machine", "move Docker off my laptop", "laptop disk full because of Docker", "is my GPU actually being used", or wants risky AI/GPU tools kept off the main laptop.
license: MIT
metadata:
  author: Fruit Labs
  domain: support-and-ops
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Two-machine workstation (laptop + Windows GPU box)

You get a laptop that stays light and safe while a Windows GPU box on the same network does the heavy work: one-word `ssh gpu-box` with keys (no passwords ever again), plain `docker` / `docker compose` on the laptop running containers on the box, a shared folder for assets, GPU jobs launched remotely, and a per-second GPU log that proves the card was busy. This method ran on real paid work (laptop at 96 % disk freed ~21 GB by moving Docker; renders farmed to the box). It follows OpenSSH and Microsoft's Windows OpenSSH and WSL documentation, and Docker's remote-context guidance.

## Intake

| # | Question | Default if "you decide" |
|---|---|---|
| 1 | Laptop OS (macOS/Linux/Windows) and the box's Windows edition (Home/Pro, 10/11)? | macOS laptop, Windows 11 box |
| 2 | Same LAN? Static IP / DHCP reservation for the box, or mDNS name? | DHCP reservation on the router; `HostName` in `~/.ssh/config` |
| 3 | Is the Windows account an Administrator? | Yes (common) → keys go in `administrators_authorized_keys`, not the user's `.ssh` |
| 4 | What runs on the box: Docker services, GPU renders, AI upscalers, transcription? | Docker + GPU jobs on the box; final edit/encode on the laptop |
| 5 | Must existing remote access (Remote Desktop etc.) keep working? | Yes; never change it |
| 6 | Move existing Docker containers/volumes, or start clean on the box? | Ask before migrating; start clean, migrate data by explicit export |

## Output levels

- **quick**: SSH key login + `~/.ssh/config` alias working; one remote command proven.
- **standard** (default): + shared folder, Docker on the box via `docker context`, port tunnels, `gpu_watch.sh` proof run.
- **detailed**: + WSL stays up (idle timeouts), wrapper scripts on Machine PATH, GPU job runner with logs, runbook.
- **expert**: + render/batch tuning measured (chunk size, worker mix), live progress page with ETA, backup of the box's WSL distro, power/restart policy.
- Audience: `beginner` (each Windows click-path and why), `pro` (commands only), `client-ready` (runbook of what runs where and how to recover).

## Workflow

Hard rules for the whole job: confirm with the user before any restart, firewall/security change, service install or anything destructive on the box; keep existing remote access untouched; never ask for or store the box password once keys work; third-party GPU/AI tools are installed **only on the box**, never on the laptop.

1. **Keys on the laptop.** `ssh-keygen -t ed25519 -C "laptop-to-gpu-box" -f ~/.ssh/id_ed25519_gpubox` (passphrase + macOS keychain: `ssh-add --apple-use-keychain`).
2. **OpenSSH server on the box** (elevated PowerShell, user confirms): `Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0`, `Start-Service sshd`, `Set-Service sshd -StartupType Automatic`. Firewall rule for TCP 22 on the **Private** profile only.
3. **Install the public key - the admin gotcha.** If the Windows user is in Administrators, sshd ignores `%USERPROFILE%\.ssh\authorized_keys` and reads `C:\ProgramData\ssh\administrators_authorized_keys`, which must be owned/ACL'd only by SYSTEM and Administrators:
   `icacls.exe "C:\ProgramData\ssh\administrators_authorized_keys" /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"`. Non-admin users use `%USERPROFILE%\.ssh\authorized_keys`. Details: `references/ssh-windows-setup.md`.
4. **Alias on the laptop** in `~/.ssh/config`:
   ```
   Host gpu-box
     HostName <box-lan-name-or-reserved-ip>
     User <user>
     IdentityFile ~/.ssh/id_ed25519_gpubox
     IdentitiesOnly yes
     ServerAliveInterval 30
     ControlMaster auto
     ControlPath ~/.ssh/control-%C
     ControlPersist 10m
   ```
   Test: `ssh -o BatchMode=yes gpu-box "echo ok && nvidia-smi -L"` (BatchMode fails instead of prompting: proof that keys work).
5. **Know the remote shell.** Windows OpenSSH's default shell is `cmd.exe` unless `DefaultShell` is set in `HKLM:\SOFTWARE\OpenSSH` (often PowerShell 5.1). Quote for that shell. SSH sessions did **not** pick up the *User* PATH in practice: put wrapper scripts in a folder on the **Machine** PATH and restart `sshd`.
6. **Shared folder** for assets/frames: an SMB share on one machine on the Private network, mounted on the other (`open "smb://<box-name>/<share>"` on macOS). Big sequential copies: prefer `rsync`/`scp` over SSH; SMB for browsing and tools that need a path.
7. **Docker on the box, driven from the laptop** (`references/docker-on-gpu-box.md`): WSL 2 Ubuntu with `systemd=true`, `docker.io` + compose v2 inside WSL, `.wslconfig` idle timeouts so WSL stays up, a `docker.cmd` wrapper (`@wsl -d Ubuntu -u root -- docker %*`) on the Machine PATH, then on the laptop `docker context create gpu-box --docker host=ssh://gpu-box` and `docker context use gpu-box`. Now `docker ps` and `docker compose up -d` run on the box. Bind mounts are paths **inside WSL**, not laptop paths. Quit Docker Desktop on the laptop; ask before deleting its data.
8. **Reach services**: published ports live on the box's localhost. Tunnel: `ssh -N -L 5432:localhost:5432 gpu-box` (add more `-L`), or `LocalForward` lines in the config. Don't open database ports on the LAN.
9. **Run GPU jobs remotely**: start them in a way that survives disconnects (a scheduled task, a service, or `start /b` with logs to a file; inside WSL use `tmux`/`nohup`). Heavy CPU tools (e.g. speech-to-text) run on demand only, never as always-on background services.
10. **Prove the GPU is working**: `scripts/gpu_watch.sh gpu-box <seconds> job.csv` across the **whole** job, not one `nvidia-smi` snapshot. Average < 50 % means a CPU/IO bottleneck or CPU fallback. Show a live progress view with ETA for long jobs.
11. **Batch tuning (measured on real renders)**: large chunks (30 frames, not 5: each batch reloaded the scene for ~1 min, chunk 5 nearly doubled total time); no CPU-only workers next to GPU workers (≈0 net gain, they steal CPU/heat and can stall the tail); GPU denoise beat CPU denoise (29 s → 18 s per frame at equal quality). See `references/gpu-jobs.md`.

## Quality bar

- [ ] `ssh -o BatchMode=yes gpu-box exit` succeeds (key auth, no password prompt)
- [ ] Password authentication still allowed or disabled **only** by the user's explicit decision; existing Remote Desktop access unchanged
- [ ] `administrators_authorized_keys` ACL = SYSTEM + Administrators only (Microsoft doc requirement)
- [ ] SSH and SMB allowed on the Private firewall profile only; nothing exposed to the internet
- [ ] `docker context ls` shows `gpu-box` active; `docker info` reports the box's OS/kernel (WSL), not the laptop
- [ ] Services reached via SSH tunnels; no DB ports published to the LAN
- [ ] `gpu_watch.sh` log for a full job with average utilisation recorded
- [ ] Third-party GPU/AI tools present only on the box
- [ ] Runbook lists what runs where, how to restart it, and the restart-confirmation rule

## Common mistakes

- **Key in `C:\Users\<user>\.ssh\authorized_keys` for an admin account.** Login keeps asking for a password. Fix: `administrators_authorized_keys` with the icacls ACL above.
- **Wrong ACL on that file** (inherited permissions). sshd silently ignores it. Fix: `/inheritance:r` and only SYSTEM + Administrators.
- **Commands work in RDP but "not found" over SSH.** User PATH isn't in the SSH session. Fix: Machine PATH + restart sshd, or call full paths.
- **WSL shuts down when idle** and the docker context hangs. Fix: `.wslconfig` `[general] instanceIdleTimeout=-1` and `[wsl2] vmIdleTimeout` raised; keep a systemd service running.
- **Bind-mounting a laptop path** (`-v /path/to/project:/app`) with a remote context: Docker looks for that path on the box. Fix: sync code to a path inside WSL, or bake it into the image.
- **One `nvidia-smi` look says 0 %** and someone concludes the GPU is idle (or 100 % and concludes it's fine). Fix: sample every second for the whole job.
- **`[Unknown Error]` / `[N/A]` in utilisation samples**: seen on an idle hybrid-graphics GPU. Not a failure by itself; check again under load.
- **Too many parallel jobs on the laptop** (load average 100+). Fix: send preview/batch work to the box; one job at full power beats two at half.
- **Restarting the box mid-job or for an update without asking.** Fix: always confirm restarts; schedule them.

## Verify before done

Show the output of:
1. `ssh -o BatchMode=yes gpu-box "hostname && whoami"` (no prompt).
2. `ssh gpu-box nvidia-smi -L` and `nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv`.
3. `docker context ls` and `docker info --format '{{.Name}} {{.OperatingSystem}} {{.KernelVersion}}'` (shows the WSL kernel), then `docker run --rm hello-world`.
4. A tunnelled service: `ssh -N -L 8080:localhost:8080 gpu-box &` then `curl -sI http://localhost:8080`.
5. `scripts/gpu_watch.sh gpu-box <job-seconds> job.csv` summary line for a real job.
6. Laptop disk before/after if Docker was moved (`df -h /`).

## Handover

- `~/.ssh/config` block (no secrets), key file names and where the passphrase is stored
- Box runbook: services and how to start/stop them, WSL distro name, wrapper scripts and their folder, shared folder path, firewall rules added
- Docker: context name, compose project locations inside WSL, how to switch back (`docker context use default`)
- GPU proof: the CSV and summary for a representative job
- Rules: restarts and destructive changes need confirmation; third-party tools stay on the box

## Examples

1. "Set up passwordless SSH from my Mac to my Windows gaming PC." → keys, OpenSSH server, admin-keys ACL, `gpu-box` alias, BatchMode proof.
2. "My laptop disk is full because of Docker - run Docker on the other PC instead." → WSL 2 + Docker on the box, docker context over SSH, tunnels for ports, Docker Desktop quit, freed space shown.
3. "Is my render actually using the GPU on the box?" → `gpu_watch.sh` over the whole render, summary and bottleneck advice.
4. "Install this AI upscaler, but not on my laptop." → install and run only on the box, files via the shared folder, results copied back.

## References

- `references/ssh-windows-setup.md`: Windows OpenSSH server, key placement, ACLs, default shell, PATH, firewall. Read for any SSH problem.
- `references/docker-on-gpu-box.md`: WSL 2 + Docker, `.wslconfig`, wrapper, docker context, tunnels, bind mounts. Read before moving Docker.
- `references/gpu-jobs.md`: running and measuring GPU jobs, batch tuning numbers, progress/ETA pattern.
- `references/sources.md`: official docs used.
- `scripts/gpu_watch.sh`: read-only per-second GPU sampler with summary. `gpu_watch.sh [host] [seconds] [csv]`.
