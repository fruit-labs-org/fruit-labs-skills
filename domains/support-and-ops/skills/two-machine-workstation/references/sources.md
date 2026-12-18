# Sources (checked 2026-12-18)

## Verified by reading the page on 2026-12-18
- Microsoft: OpenSSH Server configuration for Windows (`administrators_authorized_keys`, icacls command, DefaultShell registry value, only password/publickey auth, sshd restart needed): https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration
- Microsoft: WSL advanced settings (`wsl.conf` `[boot] systemd=true`; `.wslconfig` `vmIdleTimeout` default 60000 ms (Windows 11), `[general] instanceIdleTimeout` default 15000 ms, -1 disables; 8-second rule; `localhostForwarding`): https://learn.microsoft.com/en-us/windows/wsl/wsl-config
- Docker: protect the daemon socket / SSH contexts (`docker context create --docker host=ssh://...`, ControlMaster tip): https://docs.docker.com/engine/security/protect-access/

## Official docs cited, not re-opened this session
- Microsoft: Get started with OpenSSH for Windows (Add-WindowsCapability, Start-Service, firewall rule): https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse
- Microsoft: key-based authentication in OpenSSH for Windows: https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement
- Microsoft: CUDA on WSL / GPU compute: https://learn.microsoft.com/en-us/windows/wsl/tutorials/gpu-compute
- NVIDIA Container Toolkit install guide: https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html
- nvidia-smi query options (`nvidia-smi --help-query-gpu`): https://developer.nvidia.com/system-management-interface
- OpenSSH `ssh_config` (ControlMaster, LocalForward, IdentitiesOnly): https://man.openbsd.org/ssh_config
- Docker context command reference: https://docs.docker.com/reference/cli/docker/context/create/

## Proven practice (anonymised, from real jobs)
- Laptop + Windows GPU box, key-only SSH, `gpu-box` alias; SSH sessions not seeing User PATH; Docker in WSL with `docker.cmd` wrapper and docker context; WSL idle timeouts; tunnels; third-party tools only on the box; restart confirmation; render tuning numbers (chunk 30 vs 5, no CPU workers, GPU denoise 29 s → 18 s).
- `gpu_watch.sh` was run read-only against a real GPU box for 5 samples (worked; idle samples returned `[Unknown Error]` for utilisation, now reported in the summary) and against a fake generator.

## Not verified this session
- `vmIdleTimeout=-1` semantics: Microsoft's table documents -1 only for `instanceIdleTimeout`; -1 for `vmIdleTimeout` worked in practice but is not documented.
- Whether newer Windows builds changed the default sshd shell or PATH behaviour.
