# Sources (checked 2026-12-18)

- git bisect, including `run` exit codes (0 good, 125 skip, 1–127 bad): https://git-scm.com/docs/git-bisect
- zsh FAQ: unquoted variables are not word-split by default (`SH_WORD_SPLIT`, `${=var}`): https://zsh.sourceforge.io/FAQ/zshfaq03.html
- PowerShell execution policies (scopes, Process scope, Bypass; not a security boundary): https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_execution_policies
- Windows OpenSSH server configuration (DefaultShell, sshd_config, PATH): https://learn.microsoft.com/windows-server/administration/openssh/openssh-server-configuration
- Win32-OpenSSH DefaultShell wiki: https://github.com/PowerShell/Win32-OpenSSH/wiki/DefaultShell
- WSL systemd support: https://learn.microsoft.com/windows/wsl/systemd
- DISM / WSL feature enable failures (community Q&A, used for log locations and RestoreHealth): https://learn.microsoft.com/en-us/answers/questions/1886114/how-to-fix-wsl-not-installing-issue
- Google SRE book, Postmortem culture (blameless postmortems): https://sre.google/sre-book/postmortem-culture/
- Google SRE workbook, Postmortem culture: https://sre.google/workbook/postmortem-culture/

## Proven material
The six-rule method and the six real cases come from Fruit Labs production work (render pipelines, archive verification, remote Windows/WSL compute nodes). They are anonymised.

## Not independently verified
- That Windows OpenSSH sessions omit **User** PATH entries is our observed behaviour on one Windows 11 machine. It isn't documented by Microsoft. Treat it as "check `env` in the session".
- Our case tied DISM `0x8000ffff` to a pending reboot. Microsoft documents the code only as a generic failure, so other causes exist.
- The pending-reboot registry keys are the widely used community checks, not one Microsoft-documented list.
