# Windows side: OpenSSH, PATH, policy, reboots, networking

## OpenSSH server
```powershell
# elevated PowerShell
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Get-Service sshd | Set-Service -StartupType Automatic
Start-Service sshd
Get-NetFirewallRule -Name *OpenSSH* | Select Name, Enabled, Profile   # installer adds a TCP 22 rule
```
- **Config file:** `C:\ProgramData\ssh\sshd_config`. Restart sshd after every edit (`Restart-Service sshd`). Back up the file first.
- **Hardening lines:**
  - `PasswordAuthentication no`
  - `PubkeyAuthentication yes`
  - Optionally `AllowUsers <user>`
- **Firewall:** restrict the rule's scope to the LAN or VPN subnet. Don't expose port 22 to the internet. Use a VPN or mesh (for example Tailscale or WireGuard) for remote access.
- **Admin users' keys** go in `C:\ProgramData\ssh\administrators_authorized_keys`, not in `~\.ssh\authorized_keys`. Fix the ACL with:
  `icacls.exe "$env:ProgramData\ssh\administrators_authorized_keys" /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"`
  - On non-English Windows, use the SID `*S-1-5-32-544` instead of `Administrators`.
- **Key-based sessions have no user credential** for outbound authentication (Microsoft, by design). Mapped network drives and similar won't authenticate from an SSH session.
- **Default shell** is `cmd.exe`. You can change it with `HKLM\SOFTWARE\OpenSSH\DefaultShell`. Route A doesn't need that, because `docker.cmd` works under cmd. If you change it, quoting changes for every remote command.

## PATH inside SSH sessions
- **What we saw:** tools on the **User** PATH were missing in OpenSSH sessions, while an RDP or desktop session saw them.
- **Fix:** put the wrapper directory on the **Machine** PATH, then `Restart-Service sshd`. A long-running service keeps its old environment until it restarts.
- **Check it:**
  - `ssh gpu-box "echo %PATH%"` (under cmd)
  - `ssh gpu-box where docker`
- **Edit carefully.** Read the current value first, append to it, and never replace it:
  ```powershell
  $p = [Environment]::GetEnvironmentVariable('Path','Machine'); $p   # review
  [Environment]::SetEnvironmentVariable('Path', "$p;C:\Tools\docker", 'Machine')
  ```

## Execution policy
- `.ps1` scripts can be blocked by the execution policy. Over SSH this shows up as "running scripts is disabled on this system".
- The policy governs scripts, not executables. Route A therefore uses a `.cmd` that calls `wsl.exe`, so no policy is involved.
- If you must run a script, run it for one process only: `powershell -NoProfile -ExecutionPolicy Bypass -File C:\Tools\x.ps1`.
- Never set `Unrestricted` or `Bypass` at LocalMachine scope to make the error go away.

## Pending reboot before servicing
Before `wsl --install`, `dism /online /enable-feature …` or Windows updates, check:
```powershell
$keys = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending',
        'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'
$keys | ForEach-Object { "{0} = {1}" -f $_, (Test-Path $_) }
(Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager' -Name PendingFileRenameOperations -EA SilentlyContinue) -ne $null
```
- If any of these is `True`, **ask the user**, reboot, then continue. In our case DISM gave `0x8000ffff` because a reboot was pending.
- If it still fails after the reboot, read `C:\Windows\Logs\DISM\dism.log`, then run `DISM /Online /Cleanup-Image /RestoreHealth` and retry.
- Rebooting over SSH: `shutdown /r /t 60 /c "planned: WSL feature install"` gives logged-in users a warning. Expect the SSH session to drop. Poll with `ssh -o ConnectTimeout=5 gpu-box ver` until it's back.

## WSL settings that matter here
- **`/etc/wsl.conf` (in the distro):**
  - `[boot] systemd=true` (Windows 11 / Server 2022; WSL from the Store, check with `wsl --version`)
  - Apply with `wsl --shutdown` and wait about 8 seconds (Microsoft's "8 second rule").
- **`%UserProfile%\.wslconfig` (global, on Windows):**
  - `[general] instanceIdleTimeout` defaults to `15000` ms before an idle distro shuts down. `-1` disables auto shutdown. Set it if long-running containers stop when nobody is connected.
  - `[wsl2] vmIdleTimeout` defaults to `60000` ms before an idle VM shuts down (Windows 11).
  - `[wsl2] memory` and `processors` cap the VM. The defaults are 50% of RAM and all logical processors.
  - `[wsl2] networkingMode=mirrored` (Windows 11 22H2+) mirrors Windows interfaces into Linux. LAN clients can then reach services in WSL subject to the Windows and Hyper-V firewall (`firewall=true` by default).
- **Under NAT (the default),** WSL services are reachable from Windows via `localhost` (`localhostForwarding=true`), but not from the LAN.

## Route B: SSH straight into WSL
1. In Ubuntu: `sudo apt-get install -y openssh-server`. In `/etc/ssh/sshd_config.d/10-port.conf` set `Port 2222` and `PasswordAuthentication no`. Then `sudo systemctl enable --now ssh`.
2. Reach it one of two ways:
   - **Mirrored networking**, plus a Windows and Hyper-V firewall rule for TCP 2222 scoped to the LAN.
   - **No inbound changes:** `ProxyJump` through Windows sshd: `Host gpu-wsl / HostName localhost / Port 2222 / ProxyJump gpu-box`. This works because Windows reaches WSL on `localhost`.
3. Then use `docker context create gpu-wsl --docker host=ssh://gpu-wsl`. No wrapper is needed, because `docker` is native there.
- **Trade-off:** route B is cleaner for Linux tooling (rsync, bind mounts into `~/work`), but it's a second sshd to patch. Route A has one sshd and needs the wrapper.
