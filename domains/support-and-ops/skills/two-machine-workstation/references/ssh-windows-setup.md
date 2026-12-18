# Windows OpenSSH server for key-only login from a laptop

Run every elevated command only after the user confirms. Nothing here touches Remote Desktop settings.

## 1. Install and start (elevated PowerShell on the box)
```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'OpenSSH.Server*'
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Start-Service sshd
Set-Service -Name sshd -StartupType 'Automatic'
Get-NetFirewallRule -Name *OpenSSH* | Select-Object Name, Enabled, Profile
```
If a rule exists for all profiles, restrict it to Private (ask first): `Set-NetFirewallRule -Name OpenSSH-Server-In-TCP -Profile Private`. Make sure the Wi-Fi/Ethernet network is set to Private.

## 2. Put the public key in the right file
Is the account an admin? `net localgroup Administrators`.

**Admin account** (most home PCs):
```powershell
# paste the ONE line from the laptop's ~/.ssh/id_ed25519_gpubox.pub
$key = 'ssh-ed25519 AAAA... laptop-to-gpu-box'
Add-Content -Path C:\ProgramData\ssh\administrators_authorized_keys -Value $key -Encoding ascii
icacls.exe "C:\ProgramData\ssh\administrators_authorized_keys" /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"
```
**Standard account:** append to `C:\Users\<user>\.ssh\authorized_keys` (the user and SYSTEM need access; no other users).

Encoding matters: a UTF-16 file (PowerShell 5.1 `>` redirection default) is not read. Use `-Encoding ascii` or `utf8` as above.

## 3. Test from the laptop
```sh
ssh -v -o BatchMode=yes gpu-box exit     # -v shows "Offering public key" / "Authenticated using publickey"
```
Server-side logs: Event Viewer → Applications and Services Logs → OpenSSH → Operational, or set `SyslogFacility LOCAL0` in `C:\ProgramData\ssh\sshd_config` to log under `C:\ProgramData\ssh\logs` (restart sshd after editing).

## 4. Default shell
Default is `cmd.exe`. To make PowerShell the default (elevated, ask first):
```powershell
New-ItemProperty -Path "HKLM:\SOFTWARE\OpenSSH" -Name DefaultShell -Value "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -PropertyType String -Force
```
Remote commands are then parsed by that shell: quote accordingly. For a one-off in the other shell: `ssh gpu-box "cmd /c ver"` or `ssh gpu-box "powershell -NoProfile -Command Get-Date"`.

## 5. PATH for wrapper scripts
Observed: SSH sessions did not see entries added only to the *User* PATH. Put wrappers in e.g. `C:\tools\bin` and add it to the **Machine** PATH without clobbering it:
```powershell
$p = [Environment]::GetEnvironmentVariable('Path','Machine')
[Environment]::SetEnvironmentVariable('Path', "$p;C:\tools\bin", 'Machine')
Restart-Service sshd   # new sessions pick it up
```

## 6. Hardening (only with the user's decision)
- After keys work for everyone who needs SSH, `PasswordAuthentication no` in `sshd_config` (restart sshd). Keep a local console/RDP path to recover.
- `AllowUsers <user>` (lower case, per Microsoft docs).
- Only Windows OpenSSH auth methods are `password` and `publickey`.
