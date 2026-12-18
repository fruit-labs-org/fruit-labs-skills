---
name: desktop-linux-app
description: Packages and ships a Linux desktop app that installs and launches correctly on current Ubuntu LTS and Fedora, with a menu entry, icon, file associations and updates. Covers choosing AppImage, .deb, .rpm, Flatpak (Flathub) or Snap, setting a glibc baseline, desktop entries and AppStream metainfo, Wayland/X11 checks, signing repos and checksums. Use when the user asks to "make a Linux version", "build an AppImage/.deb/.rpm/Flatpak", "publish on Flathub", fix "GLIBC_2.xx not found", "app doesn't show in the menu", or support Ubuntu/Fedora.
license: MIT
metadata:
  author: Fruit Labs
  domain: desktop-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Linux app: package once, run on Ubuntu and Fedora

You get a Linux build that a user installs the way their distro expects, sees in the app menu with the right icon, launches on Wayland and X11, and receives updates. Binaries are built against a stated glibc baseline so they run on the oldest supported target. The packages pass `desktop-file-validate`, `appstreamcli validate` (or `flatpak-builder-lint` for Flathub), `lintian`/`rpmlint` where relevant, and a clean-VM launch on each target.

## Intake

1. **Targets:** which distros/versions? Default: **Ubuntu 24.04 LTS and 26.04 LTS, Fedora (current and previous: 45 and 44)**, x86_64 first, aarch64 if users ask.
2. **Format(s):** Default: **Flatpak (Flathub) + AppImage** for consumer apps; **.deb + .rpm** for company fleets or apps needing system integration (services, udev rules, CLI on PATH). Decision guide below.
3. **Stack:** Tauri/Electron/Qt/GTK/.NET/Python? Default: keep the existing one; see `desktop-cross-platform` for Tauri/Electron bundler settings.
4. **System access:** does the app need USB/serial devices, printers, background services, arbitrary file system? Default: **no** (sandbox-friendly). Yes pushes toward .deb/.rpm or careful Flatpak permissions.
5. **Updates:** Default: **Flathub / distro repo** handles updates; AppImage uses embedded update info (zsync) or the app's own updater.
6. **Licence:** open source or proprietary? Affects Flathub listing rules and whether you bundle libs.

### Format decision guide

| Format | Use when | Watch out |
|---|---|---|
| **Flatpak (Flathub)** | Consumer desktop app; one build for all distros; sandbox + store discovery | Permissions (`finish-args`) reviewed on Flathub; portals for files/printing; runtime choice |
| **AppImage** | Portable single file, no install, no root; quick betas | Build on the oldest target (glibc); needs FUSE (`libfuse2`/`libfuse2t64`) or `--appimage-extract-and-run`; no menu entry unless integrated |
| **.deb** | Ubuntu/Debian fleets, services, apt repo | Build per Ubuntu LTS or on the oldest; maintainer scripts must be idempotent |
| **.rpm** | Fedora/RHEL-family fleets | `rpmbuild` spec, dnf repo, sign with GPG |
| **Snap** | Ubuntu-centric audience, Snap Store discovery | Confinement and store review; not default on Fedora |

## Output levels

- `quick`: one package format (AppImage or .deb) that launches on the main target, with checksum.
- `standard` (default): Flatpak manifest + AppImage (or .deb + .rpm), desktop entry, icons, metainfo, glibc baseline check, clean-VM test on Ubuntu LTS and Fedora.
- `detailed`: plus CI matrix (GitHub Actions `ubuntu-24.04` + Fedora container + arm64 runner), Flathub submission PR, signed apt/dnf repo.
- `expert`: plus aarch64 builds, delta updates, Wayland-specific fixes (portals, global shortcuts), enterprise install docs.
- Audience: `beginner` explains each format; `pro` gives commands; `client-ready` adds a bullet release report.

## Workflow

1. **Project memory.** Read/create `AGENTS.md` (formats, app ID in reverse-DNS `com.example.App`, build commands, baseline) and `MEMORY.md`.
2. **App ID and files.** One reverse-DNS ID used everywhere: desktop file `com.example.App.desktop`, metainfo `com.example.App.metainfo.xml`, icons `hicolor/{scalable,128x128,256x256,512x512}/apps/com.example.App.{svg,png}`. Templates in `references/desktop-integration.md`.
3. **Set the glibc baseline.** Build native binaries on the oldest target you support (container `ubuntu:24.04` for "24.04+ and current Fedora"). Check with `python3 scripts/glibc_baseline.py path/to/binary` (needs `objdump` from binutils on Linux) or feed it saved `objdump -T` output. The highest `GLIBC_x.y` it reports must be ≤ the oldest target's glibc.
4. **Flatpak.** Manifest in `references/packaging.md`. Pick the runtime that matches the toolkit: `org.freedesktop.Platform` 25.08 (current 26.08 also available), `org.gnome.Platform` 49+, `org.kde.Platform` 6.10+. Build and test: `flatpak-builder --user --install --force-clean build-dir com.example.App.yml && flatpak run com.example.App`. Lint: `flatpak run --command=flatpak-builder-lint org.flatpak.Builder manifest com.example.App.yml`.
5. **AppImage.** Use the framework bundler (Tauri `appimage` target, electron-builder `AppImage`) or `linuxdeploy` + `appimagetool`, built in the baseline container. Embed update info if you serve updates.
6. **.deb / .rpm.** Framework bundlers produce both; for custom apps use `dpkg-deb --build` / `rpmbuild -bb` from templates in `references/packaging.md`. Declare real dependencies (`Depends:` / `Requires:`), not "everything".
7. **Show it locally.** Run on a clean VM of each target (Ubuntu LTS GNOME, Fedora Workstation; one Wayland session, one X11/XWayland check), demo to the user, get approval.
8. **Sign and checksum.** `sha256sum * > SHA256SUMS`, sign with GPG (`gpg --detach-sign --armor SHA256SUMS`). Repos: signed `Release`/`repomd.xml`; publish the public key over HTTPS.
9. **Release after approval.** Flathub: PR to `flathub/flathub` with the manifest; updates via the app's Flathub repo. Downloads and repos on an HTTPS host with valid SSL. Report as bullets.
10. **Update `MEMORY.md`.**

## Quality bar

- [ ] `desktop-file-validate com.example.App.desktop` reports no errors.
- [ ] `appstreamcli validate --pedantic com.example.App.metainfo.xml` passes (Flathub: `flatpak-builder-lint` passes).
- [ ] App appears in GNOME and KDE menus with correct icon at 1x and 2x scale.
- [ ] Highest required GLIBC symbol ≤ oldest target's glibc (script output shown).
- [ ] Launches on Ubuntu 24.04/26.04 and current Fedora, Wayland session; no XWayland-only assumptions (window position, global hotkeys) without fallback.
- [ ] Flatpak `finish-args` minimal; no `--filesystem=host` unless justified in `AGENTS.md`; uses portals for file open/save and printing.
- [ ] Files follow XDG: config in `$XDG_CONFIG_HOME`, data in `$XDG_DATA_HOME`, cache in `$XDG_CACHE_HOME`.
- [ ] .deb passes `lintian` without errors; .rpm passes `rpmlint` without errors.
- [ ] Uninstall removes binaries and menu entry; user data stays.
- [ ] Downloads published with `SHA256SUMS` and a GPG signature over HTTPS.
- [ ] Accessibility: works with Orca screen reader (toolkit accessibility enabled), keyboard-only operation, WCAG 2.2 AA contrast.

## Common mistakes

- **`GLIBC_2.39 not found`.** Built on a newer distro than the user runs. Fix: build in the oldest target's container; check with the script.
- **AppImage won't start: "dlopen(): error loading libfuse.so.2".** Ubuntu 24.04+ ships FUSE 3 by default; the FUSE 2 package is `libfuse2t64`. Fix: document `sudo apt install libfuse2t64`, or run with `--appimage-extract-and-run`; newer AppImage runtimes reduce this, check your tooling.
- **Icon missing in the dock (Wayland).** `StartupWMClass` / app ID doesn't match the desktop file name. Fix: set the window's app ID to `com.example.App` and name the desktop file the same.
- **Flatpak can't see user files.** Expected: use the FileChooser portal (GTK/Qt/Electron/Tauri use it when sandboxed). Don't request `--filesystem=home` to dodge it.
- **Using an end-of-life runtime.** Freedesktop 24.08 is EOL; Flathub warns. Fix: move to 25.08 or 26.08 and rebuild.
- **Hard-coding `/usr/share/...` paths.** Breaks in Flatpak (`/app`) and AppImage (mount point). Resolve paths relative to the executable or via XDG.
- **Post-install scripts that fail on reinstall.** Make `postinst`/`%post` idempotent; never delete user data in `prerm`.
- **Shipping only x86_64 when users run Arm laptops.** Add aarch64 via `ubuntu-24.04-arm` runners when asked.

## Verify before done

Show:
```bash
python3 scripts/glibc_baseline.py dist/app-binary --max 2.39   # Ubuntu 24.04 ships glibc 2.39
desktop-file-validate packaging/com.example.App.desktop
appstreamcli validate --pedantic packaging/com.example.App.metainfo.xml
sha256sum -c SHA256SUMS
```
Plus a screenshot or log of the app launched on each target VM, and the menu entry visible. Record results in `MEMORY.md`.

## Handover

- Packages (Flatpak bundle or Flathub link, AppImage, .deb, .rpm) with `SHA256SUMS` + signature.
- Manifest/spec/control files, desktop file, metainfo, icons in `packaging/`.
- Install instructions per distro in plain words, including the FUSE note for AppImage.
- `AGENTS.md`: build commands, baseline, env var names (`GPG_KEY_ID`, `GPG_PRIVATE_KEY` secret name).
- Release report as bullets: what, where, version + commit, what's left.

## Examples

1. "Make a Linux version of my Tauri app for Ubuntu and Fedora." → Tauri bundle targets deb/rpm/appimage built in an `ubuntu:24.04` container, desktop file and icons checked, clean-VM tests.
2. "Publish my GTK app on Flathub." → Flatpak manifest on GNOME runtime, metainfo with screenshots and release notes, lint passes, Flathub submission PR checklist.
3. "Users get GLIBC_2.38 not found on Ubuntu 22.04." → baseline report, decision to build in a 22.04 container (glibc 2.35) or drop 22.04 (its standard support ends April 2027), rebuilt binary, re-verified.
4. "We need an apt repo for our internal tool." → .deb with service unit, signed repo layout, install script that adds the key with `signed-by`, upgrade test.

## References

- `references/packaging.md`: Flatpak manifest, AppImage, .deb control, .rpm spec templates; CI matrix. Read at steps 4–6.
- `references/desktop-integration.md`: desktop entry, metainfo, icons, MIME types, XDG paths, Wayland notes. Read at step 2.
- `references/sources.md`: official docs and facts checked 2026-12-18.
- `scripts/glibc_baseline.py`: reports the highest GLIBC/GLIBCXX symbol versions a binary needs.
