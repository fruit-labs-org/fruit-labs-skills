---
name: safe-storage-cleanup
description: Frees disk space on a developer machine (macOS, Windows, Linux) without losing anything that matters - read-only size report first, rebuildable caches cleared with their official commands (npm, pnpm, yarn, pip, uv, Homebrew, Xcode DerivedData, simulators, Gradle, Docker), and anything else archived by copy, checksum-verify and count before an explicit, confirmed delete of an exact path list that refuses symlinks and protected folders. Use when the user says "my disk is full", "free up space", "clean my Mac", "delete old projects", "archive to external drive", "clear caches", "Docker is eating my disk", or asks to delete or move many files or folders.
license: MIT
metadata:
  author: Fruit Labs
  domain: support-and-ops
  level: proven
  version: 1.0.1
  last_verified: 2026-12-18
---

# Safe storage cleanup

You get disk space back with zero accidental loss: a read-only size report, a written list of exact paths with sizes, caches cleared only through their tools' own commands, archives that are copied, SHA-256-verified and counted before any original is removed, and deletions that happen only after the user types yes. This skill exists because of a real incident: a "delete rejected files" bulk cleanup followed a symlink inside a scratch folder, trashed ~120 personal files from Downloads, the Trash was emptied, and there was no backup. Every rule below closes one of those gaps.

## Intake

| # | Question | Default if "you decide" |
|---|---|---|
| 1 | How much space do you need, and by when? | Get the disk under 80 % used (macOS and SSDs slow down and updates fail when nearly full) |
| 2 | Is there a current backup (Time Machine, File History, restic/Borg, cloud)? | Assume no → only caches until a backup or verified archive exists |
| 3 | Where may archives go? (external drive, NAS, second machine, cloud) | External drive or second machine; never only the same disk |
| 4 | Which folders are off-limits? | Downloads, Documents, Desktop, Pictures, Movies, Music, mail, cloud-sync folders, password stores, `~/.ssh` - untouched unless the user names them |
| 5 | May tools re-download things later (slower next build)? | Yes for package caches; no for anything not rebuildable |

## Output levels

- **quick**: `disk_report.sh` + top 5 safe cache commands with expected savings; nothing deleted.
- **standard** (default): report → caches cleared (each command confirmed) → explicit archive list → `archive_verify.sh` copy+verify → user-confirmed delete → before/after free space.
- **detailed**: + Docker review (`docker system df -v`) and move to a second machine if available, simulator/SDK pruning, large-file hunt with owner decisions.
- **expert**: + recurring hygiene (monthly cache prune, Docker build-cache limits, Xcode archive policy), backup set up or verified, restore test from the archive.
- Audience: `beginner` (explain what each folder is and what rebuilding costs), `pro` (commands and sizes), `client-ready` (report: what was removed, where archives are, how to restore).

## Workflow

**Non-negotiable rules** (from the incident):
- Delete only an **explicit list of absolute paths** the user has seen. Never `find ... | xargs rm`, never `rm -rf` on a computed or glob path, never "everything in this folder except...".
- **Symlinks:** run `find <path> -type l` and `readlink` first; skip links; never let a delete follow a link out of the folder.
- Show the **exact list + total size** and **wait for "yes"**. A yes for one list is not a yes for the next.
- Never touch Downloads, Documents, Desktop (and the other folders in intake #4) unless the user names them.
- Never script Finder / System Events against the Trash; never empty the Trash for the user.
- Archive = **copy → checksum-verify → count → only then delete** the original.

1. **Measure (read-only).** `scripts/disk_report.sh "$HOME" 20` → free space, known caches with size, rebuild cost and official clean command, largest top-level folders (symlinks shown, not followed). On Windows: Settings → System → Storage, or `Get-PSDrive C` and `dism /Online /Cleanup-Image /AnalyzeComponentStore`.
2. **Caches first** (rebuildable, use the tool's own command; confirm each). Table with rebuild cost: `references/cache-catalog.md`. Highlights:
   - `npm cache verify` / `npm cache clean --force`, `pnpm store prune`, `yarn cache clean`, `pip cache purge`, `uv cache prune`
   - `brew cleanup -n` (preview) then `brew cleanup --prune=all`
   - Xcode: close Xcode, remove `~/Library/Developer/Xcode/DerivedData/*` contents; `xcrun simctl delete unavailable`; old `iOS DeviceSupport` versions. **Not** `Xcode/Archives` (shipped builds + dSYMs) without asking.
   - Gradle: `./gradlew --stop`, then remove old version folders in `~/.gradle/caches` (keep the current one)
   - Docker: `docker system df` first. `docker builder prune` and `docker image prune` are safe-ish; `docker volume prune` / `docker system prune --volumes` **can delete databases**: list volumes and ask per volume.
3. **Move heavy engines off the laptop** if a second machine exists: Docker to the GPU box (see `two-machine-workstation`). In practice this freed ~21 GB on a laptop at 96 % full.
4. **Build the archive list.** From the report, propose candidates (old projects, renders, VM images, installers the user named). Write them to `cleanup-list.txt`, one absolute path per line, and show it with sizes. User edits/approves.
5. **Plan:** `scripts/archive_verify.sh cleanup-list.txt /Volumes/<Drive>/archive-YYYY-MM --plan` → shows OK/SKIP per entry (symlink, parent is a symlink, protected folder, missing, name clash, destination already has it) and the total.
6. **Copy + verify:** same command without `--plan`. Each entry is copied with `rsync -a`, then file count, folder count and every file's SHA-256 are compared; manifests go to `<dest>/.archive_manifests/`. Nothing is deleted; the script prints the exact delete commands.
7. **User checks the archive** (opens a few files on the archive drive). Then either the user runs the printed commands, or `archive_verify.sh ... --delete`, which re-verifies and asks on the terminal: type `yes` to delete exactly the verified paths. Anything changed since verification is **kept**.
8. **Measure again** (`df -h /`) and report before/after. Note: on macOS, local Time Machine snapshots and APFS purgeable space can delay the visible gain (`tmutil listlocalsnapshots /`); explain rather than delete snapshots.

## Quality bar

- [ ] A read-only report exists before any change (`disk_report.sh` output saved)
- [ ] Every deleted path was on a list the user approved; list and total size shown before the yes
- [ ] No path inside Downloads/Documents/Desktop (or other protected folders) unless explicitly named by the user
- [ ] `find -type l` run on every folder to delete; no symlink followed; entries with links handled by hand
- [ ] Archives: file count, folder count and SHA-256 of every file match (manifest kept on the archive)
- [ ] Archive is on a different physical device from the original
- [ ] Caches cleared only with official commands; Docker volumes reviewed one by one
- [ ] Nothing emptied from the Trash/Recycle Bin by the agent
- [ ] Before/after free space reported with what was removed and where archives live

## Common mistakes

- **Bulk delete of "everything in this folder".** A symlink inside points to a personal folder; the delete follows it (the real incident). Fix: explicit list, `find -type l` first, tools that refuse links.
- **"It's in the Trash, so it's safe."** Then the Trash gets emptied. Fix: verified archive on another device before deleting; the agent never empties the Trash.
- **Deleting Xcode Archives as "cache".** Loses dSYMs needed to symbolicate crash reports of shipped versions. Fix: archive them, don't delete.
- **`docker system prune -a --volumes`.** Wipes database volumes. Fix: `docker system df -v`, list volumes, ask per volume, export before removal.
- **Cleaning `~/Library/Caches` wholesale.** Apps lose sessions/state and rebuild everything at once. Fix: per-app, biggest first, with the app closed.
- **Copy without verify.** A flaky USB drive writes corrupt files silently. Fix: SHA-256 compare every file; keep the manifest.
- **Archive on the same disk.** Frees nothing and protects nothing. Fix: different device.
- **Third-party "cleaner" apps** with broad permissions. Fix: use the tools' own commands; risky tools stay off the main machine.

## Verify before done

Show:
1. `disk_report.sh` output before, and `df -h /` before and after.
2. `archive_verify.sh` output: plan (OK/SKIP reasons), `VERIFIED files=N dirs=M sha256 match` for each entry, the delete confirmation or the printed commands.
3. Manifest files present on the archive: `ls <dest>/.archive_manifests/`; spot check: `cd <dest>/<entry> && shasum -a 256 -c <dest>/.archive_manifests/<entry>.sha256 | tail -3` for folder entries (on Linux `sha256sum -c`); single-file entries: compare `shasum -a 256 < <dest>/<file>` with the manifest.
4. For each cache command: the command run and the space it reported freeing.
5. A statement that Downloads/Documents/Desktop were not touched (or were named by the user).

## Handover

- Before/after report with space freed per action
- Archive location (device + folder), manifest folder, and how to restore (`rsync -a <dest>/<entry> <original-parent>/`)
- The approved list file (`cleanup-list.txt`) kept with the archive
- Hygiene plan: monthly `brew cleanup`, package cache prune, Docker build-cache prune, DerivedData clear; backup recommendation if none exists

## Examples

1. "My Mac says the disk is almost full - free up space safely." → report, cache commands with sizes, user picks, before/after shown, no personal folders touched.
2. "Archive my old client projects to the external drive and remove them from the laptop." → explicit list, plan with SKIPs explained, copy+verify, user checks drive, confirmed delete.
3. "Docker is using 40 GB, clean it." → `docker system df -v`, safe prunes, volume-by-volume decisions, offer to move Docker to the second machine.
4. "Delete the rejected renders in the scratch folder." → `find -type l` reveals a link to Downloads; link skipped; only listed render folders archived/deleted after yes.

## References

- `references/cache-catalog.md`: cache locations per OS/tool, clean command, rebuild cost, risk. Read before clearing caches.
- `references/incident-and-rules.md`: the real incident, failure chain, and the rule each step enforces. Read when a user pushes for a fast bulk delete.
- `references/sources.md`: official tool docs.
- `scripts/disk_report.sh`: read-only size report. `disk_report.sh [path] [top_n]`.
- `scripts/archive_verify.sh`: explicit-list archiver. `archive_verify.sh LIST DEST [--plan|--delete]`.
