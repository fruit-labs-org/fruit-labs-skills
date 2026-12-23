---
name: docker-remote-wsl2
description: Set up and run Docker on a remote Windows box through WSL2 Ubuntu with the docker.io engine, and drive it from a laptop with `docker context` over SSH. This puts builds, GPU jobs and long-running containers on a second machine. It covers OpenSSH on Windows, PATH and execution-policy traps, pending-reboot failures, systemd in WSL, and remote bind-mount and port gotchas. Use when the user says "run docker on my Windows PC", "remote docker host", "docker context ssh", "WSL2 docker without Docker Desktop", "use the GPU box for containers", or "docker over SSH doesn't work".
license: MIT
metadata:
  author: Fruit Labs
  domain: devops-and-qa
  level: proven
  version: 1.0.1
  last_verified: 2026-12-18
---

# Docker on a remote Windows box (WSL2 + docker.io + docker context over SSH)

You get a Windows machine (`gpu-box`) that runs the Docker Engine inside WSL2 Ubuntu without Docker Desktop. The laptop drives it with `docker --context gpu-box …` over key-only SSH. The daemon is never exposed on TCP. The setup survives reboots, and every step is verified with a real `docker run`. The method was proven on a Windows gaming laptop used as a second compute node for a macOS workstation.

## Intake

1. **Which Windows version, and is WSL2 already installed?** Default: Windows 11, check with `wsl --status`.
2. **Do you need the GPU in containers?** Default: no. If yes, add the NVIDIA Container Toolkit step (see `references/gpu-and-ops.md`).
3. **How should SSH land: on Windows (A) or straight in WSL (B)?** Default: **A**, Windows OpenSSH plus a `docker` wrapper that forwards into WSL. Choose **B** when you also want Linux shells and file sync directly into WSL.
4. **Which Ubuntu?** Default: the current Ubuntu LTS from `wsl --install -d Ubuntu`.
5. **Is the box shared or remote?** Default: treat it as shared. Confirm before any reboot, `wsl --shutdown`, or `docker system prune`.

## Output levels

- **quick:** a working `docker --context gpu-box run --rm hello-world` from the laptop.
- **standard (default):** quick, plus systemd autostart, a reboot test, key-only SSH, and a runbook in the project `AGENTS.md`.
- **detailed:** standard, plus GPU containers, a remote build workflow (`docker buildx`), port access from the laptop, and log and disk hygiene.
- **expert:** detailed, plus hardening (firewall scope, `AllowUsers`, audit of the `docker` group), monitoring of the box, and a recovery runbook.
- **Audience:**
  - `beginner`: explain each layer (Windows → WSL VM → Ubuntu → dockerd)
  - `pro`: commands only
  - `client-ready`: one-page setup plus a recovery sheet

## Workflow

The layers are laptop `docker` CLI → SSH → Windows OpenSSH (`sshd`) → `docker.cmd` wrapper → `wsl.exe` → Ubuntu `docker` CLI → `dockerd` (systemd).

1. **Pre-flight on Windows** (elevated PowerShell, run in person or over an existing admin session):
   - Check for a pending reboot first (see `references/windows-side.md`). DISM fails with `0x8000ffff` while a reboot is pending.
   - Run `wsl --install -d Ubuntu`, or `wsl --update` if WSL already exists. Then `wsl --status` must show default version 2.
   - Reboot if the installer asks. **Ask the user before rebooting a shared box.**
2. **Inside Ubuntu**, run as the WSL user:
   ```bash
   sudo apt-get update && sudo apt-get install -y docker.io      # distro-maintained engine
   printf '[boot]\nsystemd=true\n' | sudo tee /etc/wsl.conf      # back up first if the file exists
   ```
   Then run `wsl --shutdown` from Windows and reopen Ubuntu. Then:
   ```bash
   sudo systemctl enable --now docker
   sudo usermod -aG docker "$USER"     # root-equivalent, see Quality bar
   ```
   Reopen the shell and check with `docker run --rm hello-world`.
   - Don't mix `docker.io` with Docker's `docker-ce` packages. Pick one. Docker's docs remove `docker.io` before installing `docker-ce`.
3. **Windows OpenSSH server:**
   - Install and start it: `Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0`, then `Set-Service sshd -StartupType Automatic; Start-Service sshd`.
   - Add the laptop's **public** key. For an admin account it goes in `C:\ProgramData\ssh\administrators_authorized_keys` with ACLs for Administrators and SYSTEM only.
   - Set `PasswordAuthentication no` in `C:\ProgramData\ssh\sshd_config`, then `Restart-Service sshd`.
   - From the laptop, `ssh gpu-box whoami` must work with no password.
4. **The `docker` wrapper on Windows (route A).** The docker CLI on the laptop runs `docker system dial-stdio` on the remote host, so `docker` must resolve **inside the SSH session**.
   - Create `C:\Tools\docker\docker.cmd` containing:
     ```bat
     @echo off
     wsl.exe -d Ubuntu -e docker %*
     ```
   - Add `C:\Tools\docker` to the **Machine** PATH: `[Environment]::SetEnvironmentVariable('Path', $env:Path + ';C:\Tools\docker', 'Machine')`. Review the value before you set it.
   - Run `Restart-Service sshd`. Our SSH sessions did **not** see User PATH entries.
   - Test from the laptop: `ssh gpu-box docker version` must print both Client and Server.
   - Don't rely on a `.ps1` wrapper. The execution policy blocks it over SSH. A `.cmd` that calls `wsl.exe` directly avoids that.
5. **Route B (optional): SSH straight into WSL.** Install `openssh-server` in Ubuntu and listen on port 2222. Make it reachable with WSL mirrored networking (`[wsl2] networkingMode=mirrored` in `%UserProfile%\.wslconfig`, Windows 11 22H2+) and a firewall rule scoped to the LAN. Or use `ProxyJump` through Windows sshd. Details are in `references/windows-side.md`.
6. **Laptop context:**
   ```bash
   # ~/.ssh/config:  Host gpu-box / HostName <lan-name-or-ip> / User <user> / IdentityFile ~/.ssh/id_ed25519
   docker context create gpu-box --docker "host=ssh://gpu-box"
   docker --context gpu-box info --format '{{.OperatingSystem}} {{.ServerVersion}}'
   ```
   - Prefer `--context gpu-box` per command, or `DOCKER_CONTEXT=gpu-box` per shell, over a global `docker context use`. That way local commands don't silently go remote.
7. **Use it correctly** (`references/gpu-and-ops.md`):
   - **Builds:** `docker --context gpu-box build -t app:dev .` sends the build context over SSH. Keep `.dockerignore` tight.
   - **Bind mounts resolve on the remote** (inside WSL). `-v $PWD:/src` points at a path that doesn't exist there. Sync files first (`rsync` to `~/work/` in WSL) or use volumes.
   - **Published ports** land in WSL. Reach them from the laptop with `ssh -L 8080:localhost:8080 gpu-box`, or with mirrored networking plus a firewall rule.
8. **Reboot test.** With the user's OK, reboot Windows. Then `docker --context gpu-box run --rm hello-world` must work with no manual steps. The first call can take a few seconds while `wsl.exe` starts the VM.
9. **Record it** in the project `AGENTS.md`: the host alias, the context name, the wrapper path, the route, and the recovery steps. Add a lesson to `MEMORY.md` for every trap you hit.

## Quality bar

- [ ] The daemon is reachable **only** through SSH. No `-H tcp://0.0.0.0:2375`, and no unauthenticated TCP socket (Docker docs: protect the daemon socket).
- [ ] SSH is key-only (`PasswordAuthentication no`) and uses ed25519 keys. The admin `authorized_keys` ACLs are restricted.
- [ ] The `docker` group membership is listed and justified. It grants root-equivalent access to the WSL distro (Docker post-install docs).
- [ ] `ssh gpu-box docker version` shows Client and Server, so the wrapper resolves from the Machine PATH.
- [ ] `systemctl is-enabled docker` reports `enabled`, and `/etc/wsl.conf` has `systemd=true`.
- [ ] A reboot test passed with no manual steps (or it's marked "not tested" with the reason).
- [ ] No Docker Desktop on the box, no mixed `docker.io` plus `docker-ce`, and no `.ps1` in the SSH path.
- [ ] GPU (if in scope): `docker run --rm --gpus all nvidia/cuda:<tag>-base-ubuntu<ver> nvidia-smi` lists the GPU.
- [ ] The runbook is in `AGENTS.md`, and the lessons are in `MEMORY.md`.

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| `docker: command not found` or `dial-stdio` errors through the context, but `docker` works on the Windows desktop | The SSH session doesn't get the User PATH | Put the wrapper folder on the **Machine** PATH and restart sshd. Check with `ssh gpu-box where docker`. |
| A wrapper `.ps1` "is not digitally signed / running scripts is disabled" | The PowerShell execution policy applies to scripts over SSH | Use a `.cmd` that calls `wsl.exe` directly. Don't loosen the machine policy. |
| `dism /enable-feature` or `wsl --install` fails with `0x8000ffff` | A pending reboot from an earlier update | Check the pending-reboot keys, reboot with the user's OK, and retry. |
| `Cannot connect to the Docker daemon` after a reboot | systemd is off in WSL, or docker isn't enabled | Set `/etc/wsl.conf` `[boot] systemd=true`, run `wsl --shutdown`, then `systemctl enable --now docker`. |
| `-v $PWD:/app` gives an empty folder | The path is resolved on the remote host | Rsync the files into WSL or use named volumes. Reserve bind mounts for paths on the remote. |
| Args are mangled when scripting contexts from zsh | `$opts` isn't word-split in zsh | Use arrays: `opts=(--context gpu-box); docker "${opts[@]}" ps`. |
| A slow build, with GBs uploaded | No `.dockerignore`, so `node_modules` and `.git` are sent over SSH | Add a `.dockerignore`. Check the "transferring context" size in the build output. |
| Containers vanish or the box feels idle | The WSL VM shut down, or Windows went to sleep | Set the box's power plan to never sleep on AC. Restart workloads with `--restart unless-stopped`. |
| Using `docker context use gpu-box` globally and then wondering why local builds are slow | The global context switch persists | Pass `--context` per command or `DOCKER_CONTEXT` per shell, and show it in the prompt. |

## Verify before done

Run these from the laptop and show the output:
```bash
ssh gpu-box whoami
ssh gpu-box docker version --format '{{.Server.Version}}'
docker --context gpu-box run --rm hello-world
docker --context gpu-box info --format '{{.OperatingSystem}} / cgroup {{.CgroupVersion}}'
```
- Optional GPU check: `docker --context gpu-box run --rm --gpus all <cuda-base-image> nvidia-smi`.
- Show the reboot test result, or "not run" with the reason.

## Handover

- An `AGENTS.md` section "Remote Docker". It lists the host alias, route A or B, the wrapper path, the context name, how to recover after a reboot, and the safety rules: no TCP socket, ask before a reboot or prune.
- `MEMORY.md` lessons, and the laptop's `~/.ssh/config` snippet with placeholders.
- Optional: `examples/docker.cmd` and the `wsl.conf` contents.

## Examples

1. "Set up my Windows gaming laptop as a docker host I can use from my Mac." → Route A end to end, with a `hello-world` run through the context and a reboot test.
2. "`docker --context win build` says docker not found but it works when I RDP in." → The agent diagnoses the Machine vs User PATH problem, moves the wrapper, restarts sshd, and verifies with `ssh gpu-box where docker`.
3. "I need CUDA containers on the RTX box, driven from my laptop." → Adds the NVIDIA Container Toolkit in WSL, runs an `nvidia-smi` container through the context, and adds a GPU utilisation check to the runbook.
4. "My compose app runs on the remote box but I can't open it in my browser." → Explains that ports land in WSL, adds an `ssh -L` tunnel or the mirrored-mode plus firewall option, and verifies with `curl`.

## References

- `references/windows-side.md`: OpenSSH config, ACLs, DefaultShell, PATH, execution policy, pending reboot, mirrored networking, route B.
- `references/gpu-and-ops.md`: GPU toolkit, remote builds, bind mounts, ports, disk cleanup, logs, keeping the box up.
- `references/sources.md`: the sources.
