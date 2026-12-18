# Docker on the GPU box (WSL 2), driven from the laptop

Why: on a real job the laptop disk was 96 % full and Docker used ~21 GB. Moving the engine to the box freed the space and kept heavy containers off the laptop. See also the `docker-remote-wsl2` skill in devops-and-qa if present.

## 1. WSL 2 + systemd (box, ask before installing)
```powershell
wsl --install -d Ubuntu        # or: wsl --update ; wsl -l -v  (must show VERSION 2)
```
Inside Ubuntu, `/etc/wsl.conf`:
```ini
[boot]
systemd=true
```
Then `wsl --shutdown` from PowerShell and reopen. Check: `systemctl is-system-running`.

## 2. Keep WSL alive: `%UserProfile%\.wslconfig`
```ini
[wsl2]
vmIdleTimeout=-1
[general]
instanceIdleTimeout=-1
```
Keep comments on their own lines in this file, never after a value. `instanceIdleTimeout=-1` is documented to disable distro auto-shutdown (default 15000 ms). `vmIdleTimeout` (Windows 11, default 60000 ms) was set to -1 in practice; Microsoft documents only the number type for it.
Changes apply after `wsl --shutdown` (wait ~8 s for the VM to stop). Restarting WSL stops all containers: ask first.

## 3. Docker engine inside WSL
```bash
sudo apt-get update && sudo apt-get install -y docker.io docker-compose-v2
sudo systemctl enable --now docker
docker run --rm hello-world
```
(Ubuntu packages shown; Docker's own apt repo is the alternative for newer versions.)
GPU in containers needs the NVIDIA Container Toolkit inside WSL and the Windows NVIDIA driver (no Linux driver inside WSL). Test: `docker run --rm --gpus all nvidia/cuda:<tag> nvidia-smi`.

## 4. Make `docker` callable over SSH on Windows
`C:\tools\bin\docker.cmd` (folder on the Machine PATH, see ssh-windows-setup.md):
```bat
@wsl -d Ubuntu -u root -- docker %*
```
Test from the laptop: `ssh gpu-box docker version`.

## 5. Docker context on the laptop
```sh
docker context create gpu-box --docker host=ssh://gpu-box --description "Docker in WSL on the GPU box"
docker context use gpu-box
docker info --format '{{.Name}} {{.OperatingSystem}} {{.KernelVersion}}'   # shows the WSL kernel
docker context use default    # switch back any time
```
SSH multiplexing (`ControlMaster auto`, `ControlPersist`) in `~/.ssh/config` makes repeated docker commands much faster (Docker docs).

## 6. Ports and files
- Published ports land on the box (WSL localhost forwarding makes them reachable on the box's `localhost`). From the laptop: `ssh -N -L 5432:localhost:5432 -L 6379:localhost:6379 gpu-box`.
- Bind mounts refer to paths on the box inside WSL (`/home/<user>/projects/app`), never laptop paths. Get code there with `git pull` inside WSL on the box (simplest), by copying over SSH to a Windows folder and reading it from WSL at `/mnt/<drive>/...` (slower filesystem), or use named volumes.
- `docker compose` with build context: the context is uploaded from the laptop to the remote engine (fine for small contexts; use `.dockerignore`).

## 7. Retire Docker Desktop on the laptop (ask first)
1. `docker context use default; docker ps -a; docker volume ls` → list anything that holds data.
2. Export data the user wants (`docker run --rm -v <vol>:/v -v "$PWD":/out alpine tar czf /out/<vol>.tgz -C /v .`), copy to the box, restore into a volume there.
3. Quit Docker Desktop. Only after the user confirms, use its own "Clean / Purge data" or uninstall to reclaim the disk image space.
