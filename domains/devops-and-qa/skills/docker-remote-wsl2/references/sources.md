# Sources (checked 2026-12-18)

- Docker: protect the daemon socket; SSH contexts (`docker context create … host=ssh://…`): https://docs.docker.com/engine/security/protect-access/
- Docker: configure remote access for the daemon: https://docs.docker.com/engine/daemon/remote-access/
- Docker: Linux post-install (the `docker` group grants root-level privileges): https://docs.docker.com/engine/install/linux-postinstall/
- Docker: install on Ubuntu (conflicting packages incl. `docker.io`; docker-ce repo): https://docs.docker.com/engine/install/ubuntu/
- `docker system dial-stdio` (hidden helper the SSH connection uses on the remote; Docker CLI source, checked 2026-12-23): https://github.com/docker/cli/blob/master/cli/command/system/dial_stdio.go
- VS Code: remote Docker over SSH (key auth, known_hosts prerequisites): https://code.visualstudio.com/docs/containers/ssh
- Microsoft: OpenSSH server configuration (DefaultShell, sshd_config, PATH): https://learn.microsoft.com/windows-server/administration/openssh/openssh-server-configuration
- Microsoft: OpenSSH key management (administrators_authorized_keys and its icacls ACL; key sessions lack outbound credentials): https://learn.microsoft.com/windows-server/administration/openssh/openssh_keymanagement
- Microsoft: WSL advanced config (`wsl.conf` boot/systemd, `.wslconfig` instanceIdleTimeout, vmIdleTimeout, networkingMode, firewall, 8-second rule): https://learn.microsoft.com/windows/wsl/wsl-config
- Microsoft: WSL systemd: https://learn.microsoft.com/windows/wsl/systemd
- Microsoft: WSL networking (NAT vs mirrored): https://learn.microsoft.com/windows/wsl/networking
- Microsoft: PowerShell execution policies: https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_execution_policies
- NVIDIA: CUDA on WSL user guide (Windows driver only; Container Toolkit; `--gpus all` only): https://docs.nvidia.com/cuda/wsl-user-guide/index.html
- NVIDIA Container Toolkit install guide: https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html

## Proven material
Route A (Windows OpenSSH → `docker.cmd` → `wsl.exe` → docker.io under systemd), the Machine PATH fix, the "call the exe, not the .ps1" rule and the DISM pending-reboot lesson come from a real two-machine setup used for render and AI-upscale jobs. They are anonymised.

## Not independently verified
- That User PATH entries are missing in OpenSSH sessions is our observation, not documented behaviour. Always check with `ssh gpu-box where docker`.
- Whether a systemd-managed dockerd keeps the distro alive past `instanceIdleTimeout` varies by WSL version. Test it on the box, and set `-1` if containers stop.
- The pending-reboot registry keys are community-standard checks, not one Microsoft list.
