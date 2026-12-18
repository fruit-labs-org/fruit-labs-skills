# GPU containers and day-to-day operations

## GPU (NVIDIA) in WSL2 containers
- Install only the **Windows** NVIDIA driver. NVIDIA: "Do not install any Linux display driver in WSL". A Linux driver overwrites the driver that is mapped in from Windows.
- Inside Ubuntu, install the **NVIDIA Container Toolkit** from NVIDIA's official apt repository (follow the current install guide). Then:
  ```bash
  sudo nvidia-ctk runtime configure --runtime=docker
  sudo systemctl restart docker
  docker run --rm --gpus all nvidia/cuda:<tag>-base-ubuntu<ver> nvidia-smi
  ```
- On WSL, `--gpus all` is the only supported selection. You can't pick a specific GPU index.
- `nvidia-container-cli: initialization error`: check the Windows build, `wsl --version`, the driver version and the toolkit version, and that dockerd is running.
- Watch utilisation from the laptop: `ssh gpu-box nvidia-smi --query-gpu=utilization.gpu,temperature.gpu --format=csv -l 1`.

## Builds
- `docker --context gpu-box build …` streams the build context over SSH. Add a `.dockerignore` (`.git`, `node_modules`, `dist`, media) and check the "transferring context" size.
- Cross-arch: an arm64 laptop driving an amd64 box builds amd64 natively. That's often the point of the setup.
- BuildKit cache lives on the remote. Prune it deliberately (`docker builder prune --filter until=168h`), with the user's OK.

## Files, mounts and ports
- Every path in `-v` / `volumes:` is resolved **on the remote** (in WSL). Choose one pattern:
  - `rsync -az --delete ./ gpu-wsl:~/work/app/` (route B), then mount `~/work/app`. Dry-run `--delete` first with `-n`.
  - Named volumes, filled by `docker cp` or an init container.
  - Bake the files into the image.
- Keep data in the Linux filesystem, not `/mnt/c`. DrvFs is slow and has odd permissions.
- Ports: `-p 8080:80` publishes inside WSL. From the laptop:
  - `ssh -N -L 8080:localhost:8080 gpu-box` (route A: Windows `localhost` forwards to WSL)
  - or mirrored mode plus a firewall rule.

## Compose
- `docker --context gpu-box compose up -d` works the same way. The same remote-path rules apply to `volumes:` and `build.context`.
- Use `restart: unless-stopped` so services return after a WSL or Windows restart. This needs systemd-enabled docker.

## Keeping the box healthy
- **Disk:**
  - Check with `docker system df`.
  - The WSL VHDX grows and doesn't shrink by itself. Compacting it needs `wsl --shutdown` plus a disk tool. Plan a maintenance window with the user.
- **Logs:** cap them in `/etc/docker/daemon.json`. Back up the file first, then `sudo systemctl restart docker`:
  `{"log-driver":"json-file","log-opts":{"max-size":"10m","max-file":"3"}}`
- **Power:** the Windows power plan must never sleep on AC. Check `powercfg /query`, and change it with the user's agreement.
- **Updates:** Windows Update can reboot the box. Use active hours, and re-run the reboot test after major updates.
- **Security:**
  - Membership of the `docker` group is root-equivalent in the distro. Keep the list short (`getent group docker`).
  - Never add `-H tcp://0.0.0.0:2375`. SSH is the transport.
- **Destructive commands** (`docker system prune -a`, `wsl --unregister`, `wsl --shutdown` while jobs run) only run with explicit user confirmation.
