# Cache catalog: what is safe to clear, how, and what it costs

Rule: use the tool's own command; close the app first; confirm each line with the user; report space freed.

| Tool | Location (typical) | Official command | Rebuild cost | Risk |
|---|---|---|---|---|
| npm | `~/.npm/_cacache` (`%LocalAppData%\npm-cache` on Windows) | `npm cache verify` (garbage-collects) or `npm cache clean --force` | re-download on next install | low |
| pnpm | store from `pnpm store path` | `pnpm store prune` (removes unreferenced packages) | re-download of pruned packages | low |
| Yarn classic / berry | `yarn cache dir` | `yarn cache clean` | re-download | low |
| pip | `pip cache dir` | `pip cache purge` | re-download wheels, rebuild sdists | low |
| uv | `uv cache dir` | `uv cache prune` (unused) or `uv cache clean` (all) | re-download | low |
| Homebrew | `brew --cache` | preview `brew cleanup -n`, then `brew cleanup --prune=all` | old versions/bottles gone | low |
| Xcode DerivedData | `~/Library/Developer/Xcode/DerivedData` | close Xcode, delete contents (or Xcode → Settings → Locations → arrow) | full rebuild + re-index per project | low |
| Simulators | `~/Library/Developer/CoreSimulator/Devices` | `xcrun simctl delete unavailable`; remove unused runtimes in Xcode → Settings → Components | re-download runtimes if needed | low–medium |
| iOS DeviceSupport | `~/Library/Developer/Xcode/iOS DeviceSupport` | delete old OS version folders | re-copied when a device on that OS connects | low |
| Xcode Archives | `~/Library/Developer/Xcode/Archives` | **archive, don't delete** | not rebuildable: holds dSYMs of shipped builds | high |
| Gradle | `~/.gradle/caches`, `~/.gradle/wrapper/dists` | `gradle --stop` / `./gradlew --stop`, then delete old version folders | slow first build, re-download | low |
| Android SDK | `$ANDROID_HOME` | Android Studio SDK Manager: remove unused platforms/system images | re-download | medium |
| Maven | `~/.m2/repository` | delete artifacts no longer built | re-download | low |
| Go | `go env GOMODCACHE` | `go clean -modcache` | re-download | low |
| Rust | `~/.cargo/registry`, project `target/` | `cargo clean` per project | full rebuild | low |
| Docker images / build cache | engine storage | `docker system df`, `docker image prune`, `docker builder prune` | re-pull / rebuild | medium |
| Docker volumes | engine storage | `docker volume ls`; ask per volume; export first | **data loss** (databases) | high |
| Browser caches | browser profile | browser's "Clear browsing data → Cached images and files" only | slower first loads | low |
| macOS user caches | `~/Library/Caches/<app>` | per app, app closed | app rebuilds; may sign out | medium |
| Windows temp / updates | `%TEMP%`, component store | Settings → Storage → Temporary files; `dism /Online /Cleanup-Image /StartComponentCleanup` | none / can't uninstall old updates after | low–medium |
| Linux package caches | apt/dnf | `sudo apt clean`, `sudo dnf clean all`; `journalctl --vacuum-time=14d` | re-download packages | low |

## Not caches (never in a "cache cleanup")
Downloads, Documents, Desktop, Pictures/Photos library, Movies, Music, Mail, Messages, cloud-sync folders (iCloud Drive, OneDrive, Dropbox, Google Drive), `~/.ssh`, `~/.gnupg`, password manager data, VM disk images (ask), Xcode Archives, Docker volumes.

## Docker space quick guide
```sh
docker system df            # summary: images, containers, volumes, build cache
docker system df -v         # per item
docker builder prune        # build cache (asks for confirmation)
docker image prune          # dangling images only; add -a for all unused (bigger, re-pulls later)
docker container prune      # stopped containers (check none are wanted)
# volumes: list, then decide one by one with the user; export first:
docker volume ls
```
Docker Desktop's disk image does not shrink immediately after pruning; its own settings/troubleshoot menu handles reclaiming.
