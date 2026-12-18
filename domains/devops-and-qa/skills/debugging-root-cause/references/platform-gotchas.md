# Platform gotchas: when it works here and fails there

## Shells
- **zsh doesn't word-split unquoted variables** (bash does). `args="-a -b"; cmd $args` passes ONE argument in zsh.
  - Use arrays: `args=(-a -b); cmd "${args[@]}"`.
  - Or split one variable explicitly: `${=args}`.
- **Non-interactive shells skip rc files.** `ssh host cmd` and cron don't read `~/.zshrc` or `~/.bashrc` the same way an interactive shell does.
  - Fix: use absolute paths, or set PATH inside the script.
- **`set -euo pipefail`** in bash scripts. Without `pipefail`, `false | tee log` exits 0.
- **CRLF line endings** in scripts made on Windows give `/bin/bash^M: bad interpreter`. Check with `file script.sh` and fix with `sed -i 's/\r$//'` (back up first).
- **Locale and sort:** `sort` order depends on `LC_ALL`. Pin `LC_ALL=C` when comparing lists.

## SSH sessions
- **The environment differs from the desktop session.** Compare `ssh host 'env | sort'` against a local terminal.
- **Windows OpenSSH:**
  - The default shell is `cmd.exe` unless `HKLM\SOFTWARE\OpenSSH\DefaultShell` is set. Quoting rules change with the shell.
  - The sshd service environment is read when the service starts. After changing the Machine PATH, run `Restart-Service sshd`.
  - In practice, the **User PATH entries may be missing** in SSH sessions. Put the tools needed over SSH on the **Machine** PATH, or call them by absolute path.
  - Administrators' keys go in `C:\ProgramData\ssh\administrators_authorized_keys` (with restricted ACLs), not in the user's `~/.ssh/authorized_keys`.
- **A host key change** gives a hard failure. Verify the new fingerprint out of band before running `ssh-keygen -R host`.

## PowerShell
- **The execution policy applies to scripts (`.ps1`), not to executables.** It isn't a security boundary.
  - Prefer calling the `.exe` directly over SSH.
  - If a script is needed, run it for that one process only: `powershell -NoProfile -ExecutionPolicy Bypass -File .\x.ps1`. The Process scope dies with the process.
  - Never set `Unrestricted` machine-wide to "fix" a bug.
- **Exit codes:** `$LASTEXITCODE` holds the native exe's code. `$?` is only a boolean. Use `exit $LASTEXITCODE` when you wrap a native command.
- **Windows PowerShell 5.1 vs `pwsh` 7** differ in encoding defaults and some cmdlets. Check `$PSVersionTable.PSVersion`.

## Windows servicing (DISM, features, updates)
- **Check for a pending reboot before DISM or feature changes.** Any of these keys means a reboot is pending:
  - `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending`
  - `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired`
  - `HKLM\SYSTEM\CurrentControlSet\Control\Session Manager` value `PendingFileRenameOperations`
  - Check from PowerShell: `Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'`
- **`0x8000ffff` ("catastrophic failure")** from DISM is generic. In our case a pending reboot caused it.
  - Reboot, then retry.
  - If it persists, read `C:\Windows\Logs\DISM\dism.log` and `C:\Windows\Logs\CBS\CBS.log`, and run `DISM /Online /Cleanup-Image /RestoreHealth`.
- **Feature names:** list them with `dism /online /get-features`. Error `0x800F080C` means an unknown feature name.
- **Restarting a remote box is disruptive.** Confirm with the user first.

## WSL2
- WSL distros stop when idle and their services stop with them. With `[boot] systemd=true` in `/etc/wsl.conf`, services start on launch. Apply changes with `wsl --shutdown`.
- Files under `/mnt/c` are slow and have odd permissions. Keep projects inside the Linux filesystem (`~/`).
- NAT networking (the default) means the LAN can't reach WSL directly. See the `docker-remote-wsl2` skill for mirrored mode and SSH options.

## Containers
- "Works on my machine": compare the image digest (`docker inspect --format '{{.Id}}'`), not just the tag.
- Architecture mismatch (`exec format error`): the arm64 Mac built an amd64-less image. Use `docker buildx build --platform linux/amd64`.
- A volume mount hides files that were baked into the image at the same path.

## Files and sync
- Symlinks: `rsync -a` copies links as links, while `cp -r` follows them on some platforms. Verify scripts must handle symlink notices explicitly.
- Case-insensitive filesystems (macOS default, Windows) hide `Image.png` vs `image.png` bugs that break on Linux.
- Check free disk space before long jobs (`df -h`). A full disk produces truncated files, not clean errors.
