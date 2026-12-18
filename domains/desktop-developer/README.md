# Desktop developer

Ship desktop apps that install cleanly, open without security warnings, work offline and update themselves, on Windows, macOS and Linux.
Covers native per-OS work plus Tauri 2 / Electron for one codebase everywhere.

- **desktop-windows-app** (starter): Windows installer (MSIX, WiX, Inno Setup), Authenticode signing and SmartScreen, offline SQLite data, printing and PDF reports, auto-update.
- **desktop-macos-app** (starter): Developer ID signing, hardened runtime, notarization with notarytool, stapling, Apple silicon/universal builds, DMG, Sparkle updates, Mac App Store vs direct.
- **desktop-linux-app** (starter): AppImage, .deb, .rpm and Flatpak/Flathub for Ubuntu LTS and Fedora, glibc baseline, desktop entries and AppStream metadata.
- **desktop-cross-platform** (starter): Tauri 2 vs Electron decision, security baseline (capabilities, contextIsolation, fuses, CSP), signed auto-updates, CI build matrix for all three OSes.
