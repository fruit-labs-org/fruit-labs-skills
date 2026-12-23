# Sources (checked 2026-12-18)

## Official tool docs (commands used in this skill)
- npm cache: https://docs.npmjs.com/cli/commands/npm-cache
- pnpm store prune: https://pnpm.io/cli/store
- Yarn cache clean: https://yarnpkg.com/cli/cache/clean
- pip cache: https://pip.pypa.io/en/stable/cli/pip_cache/
- uv cache: https://docs.astral.sh/uv/concepts/cache/
- Homebrew `brew cleanup`: https://docs.brew.sh/Manpage
- `xcrun simctl` (delete unavailable): `xcrun simctl help delete` on the machine; Apple Xcode docs: https://developer.apple.com/documentation/xcode
- Gradle daemon / caches: https://docs.gradle.org/current/userguide/directory_layout.html
- Go `go clean -modcache`: https://pkg.go.dev/cmd/go
- Docker `system df` / prune: https://docs.docker.com/reference/cli/docker/system/df/ and https://docs.docker.com/engine/manage-resources/pruning/
- Windows DISM component cleanup: https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/clean-up-the-winsxs-folder
- macOS Time Machine local snapshots (`tmutil`): `man tmutil`
- rsync `-a` (checked 2026-12-23): openrsync, which macOS ships: https://man.openbsd.org/openrsync.1 ; GNU/Samba rsync elsewhere: https://download.samba.org/pub/rsync/rsync.1
- shasum / sha256sum: `man shasum`, https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html

These pages were not re-opened this session (web search quota ran out); the commands are long-standing and were cross-checked against the tools' `--help` where installed.

## Proven practice
- The data-loss incident and rules: anonymised from a real session (scratch folder, symlink into Downloads, Trash emptied, no backup).
- Docker moved to a second machine freed ~21 GB on a laptop at 96 % full.

## Script tests (2026-12-18, macOS, bash 3.2, openrsync)
- `archive_verify.sh`: `bash -n`; fixture in a temp dir with: normal folders and a file, a symlink to a "precious" folder, a folder containing a symlink, a path through a symlinked parent, a missing path, a relative path, a `..` path, a fake-home Downloads and Desktop folder, and the fake home itself. Plan mode skipped all 8 traps with the right reason; copy mode verified 3 entries (count + SHA-256, empty dir preserved, `diff -r` identical); re-run refused to overwrite; `--delete` without a TTY refused; answering "no" deleted nothing; a file modified between verification and "yes" was KEPT while the unchanged entries were deleted; the symlink target folder was intact throughout.
- `disk_report.sh`: `bash -n`; run against a fake home with caches, a symlinked cache dir and a symlinked top-level entry; links shown as "not followed"; file count before/after unchanged (read-only).
