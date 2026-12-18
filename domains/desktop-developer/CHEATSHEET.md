# Desktop developer cheatsheet (checked 2026-12-18)

## Every project
- `AGENTS.md` (permanent facts: stack, build, sign, release commands, env var names) and `MEMORY.md` (state, next steps) at the repo root.
- Demo the release build locally (clean VM/account) and get approval before signing a release or publishing an update.
- Release reports are bullet lists: what, where (URL), version + commit, what's left. Never tables.
- One spinner component for every async state; never a frozen window.
- Update and download hosts: HTTPS only, valid SSL certificate.
- User data lives in the OS app-data folder, never next to the binary. Back up before migrations.
- No secrets in the bundle. Name env vars, keep values in the CI secret store.
- Never tell users to bypass Gatekeeper, SmartScreen or Smart App Control. Fix the signing.

## Windows
- Installer: MSIX (Store, managed fleets) · WiX v7 MSI (IT/GPO/Intune) · Inno Setup 7 (small business EXE).
- Code-signing certs issued from 1 Mar 2026 max **460 days**; keys on hardware/HSM. Azure Artifact Signing GA Jan 2026.
- Sign everything: `signtool sign /fd SHA256 /tr <ts-url> /td SHA256 …` then `signtool verify /pa /v`.
- SmartScreen = reputation. EV no longer skips it. Same publisher identity every release.
- Data: `%LOCALAPPDATA%\<Vendor>\<App>\` · SQLite `journal_mode=WAL`, `foreign_keys=ON`, `VACUUM INTO` backups.
- Silent installs: Inno `/VERYSILENT` · MSI `msiexec /i app.msi /qn`.

## macOS
- Developer ID + hardened runtime: `codesign --force --options runtime --timestamp --entitlements app.entitlements --sign "Developer ID Application: …"`; sign inside-out, not `--deep`.
- Notarize: `xcrun notarytool submit App.dmg --keychain-profile <p> --wait`; on Invalid read `notarytool log <id>`.
- Staple: `xcrun stapler staple App.dmg`; can't staple a zip.
- Check: `spctl --assess --type execute -vv App.app` → `source=Notarized Developer ID`.
- arm64 first; universal only for Intel users. macOS 26 is the last Intel release; Rosetta 2 winds down after macOS 27.
- Updates: Sparkle 2 with EdDSA, HTTPS appcast; App Store builds can't self-update.

## Linux
- Targets: Ubuntu 24.04 + 26.04 LTS, Fedora 45/44. Build on the oldest target (glibc baseline).
- Formats: Flatpak/Flathub (consumer) · AppImage (portable) · .deb/.rpm (fleets, services).
- Flatpak runtimes: Freedesktop 25.08/26.08 (24.08 EOL), GNOME 49+, KDE 6.10+. Minimal `finish-args`, use portals.
- Reverse-DNS app ID everywhere: desktop file, metainfo, icons, window app ID.
- Validate: `desktop-file-validate`, `appstreamcli validate --pedantic`, `flatpak-builder-lint`, `lintian`, `rpmlint`.
- AppImage on Ubuntu 24.04+: may need `libfuse2t64`.
- apt repos: `signed-by=` keyring, never `apt-key` or `trusted=yes`.

## Tauri 2 / Electron
- Tauri: small, low RAM, system webviews, Rust; capabilities per window, CSP never `null`.
- Electron: Chromium everywhere, Node ecosystem; only latest 3 majors patched, 8-week cadence.
- Electron baseline: `contextIsolation: true`, `sandbox: true`, `nodeIntegration: false`, validate IPC sender + args, deny `window.open`, `openExternal` https only.
- Fuses: RunAsNode off, OnlyLoadAppFromAsar on, ASAR integrity on, cookie encryption on; flip before signing.
- Tauri updater: `tauri signer generate`, `pubkey` content in config, `createUpdaterArtifacts: true`, `updater:default` permission. Back up the private key.
- CI: matrix `windows-latest` / `macos-latest` / `ubuntu-24.04` (+ arm64 runners); publish as **draft** release until approved.

## Accessibility (all platforms, WCAG 2.2 AA)
- Keyboard-only use, visible focus, 4.5:1 text contrast, targets ≥ 24×24 px, screen-reader labels (Narrator, VoiceOver, Orca).
