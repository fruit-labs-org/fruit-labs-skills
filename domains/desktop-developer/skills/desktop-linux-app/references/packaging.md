# Packaging templates

Replace `com.example.App`, `app-binary`, versions. Check runtime branches on Flathub before pinning (checked 2026-12-18: Freedesktop 25.08 and 26.08 current, 24.08 EOL; GNOME 49 stable, GNOME 51 SDK built on Freedesktop 26.08; KDE 6.10).

## Flatpak manifest (`com.example.App.yml`)

```yaml
id: com.example.App
runtime: org.freedesktop.Platform
runtime-version: '25.08'
sdk: org.freedesktop.Sdk
command: app-binary
finish-args:
  - --share=ipc
  - --socket=wayland
  - --socket=fallback-x11
  - --device=dri
  - --share=network          # only if the app uses the network
modules:
  - name: app
    buildsystem: simple
    build-commands:
      - install -Dm755 app-binary /app/bin/app-binary
      - install -Dm644 com.example.App.desktop /app/share/applications/com.example.App.desktop
      - install -Dm644 com.example.App.metainfo.xml /app/share/metainfo/com.example.App.metainfo.xml
      - install -Dm644 icon.svg /app/share/icons/hicolor/scalable/apps/com.example.App.svg
    sources:
      - type: archive
        url: https://<host>/app-1.2.0-linux-x86_64.tar.gz
        sha256: <sha256>
```
- Flathub builds from source for open-source apps where possible; proprietary apps may repackage binaries (`extra-data` or archive). Check Flathub's requirements for your case.
- Electron apps: use `org.electronjs.Electron2.BaseApp` base app; Tauri apps: GNOME runtime (WebKitGTK).
- Commands:
```bash
flatpak-builder --user --install --force-clean build-dir com.example.App.yml
flatpak run com.example.App
flatpak run --command=flatpak-builder-lint org.flatpak.Builder manifest com.example.App.yml
flatpak build-bundle ~/.local/share/flatpak/repo App.flatpak com.example.App   # single-file bundle for testers
```

## AppImage

- Build inside the baseline container: `docker run --rm -v "$PWD":/src -w /src ubuntu:24.04 bash -lc './build-linux.sh'`.
- Generic tools: `linuxdeploy --appdir AppDir -e app-binary -d com.example.App.desktop -i icon.png --output appimage` (with the appimage plugin) or `appimagetool AppDir`.
- Update info: set `UPDATE_INFORMATION="gh-releases-zsync|<owner>|<repo>|latest|App-*x86_64.AppImage.zsync"` when building, so AppImageUpdate can delta-update.
- Users on Ubuntu 24.04+: may need `libfuse2t64`; fallback `./App.AppImage --appimage-extract-and-run`.

## .deb (`DEBIAN/control`)

```
Package: example-app
Version: 1.2.0
Section: utils
Priority: optional
Architecture: amd64
Maintainer: <Vendor> <support@example.com>
Depends: libc6 (>= 2.39), libgtk-3-0t64 | libgtk-3-0, libwebkit2gtk-4.1-0
Description: One-line summary
 Longer description, indented by one space.
```
Layout: `pkgroot/usr/bin/`, `pkgroot/usr/share/applications/`, `pkgroot/usr/share/icons/hicolor/...`. Build: `dpkg-deb --root-owner-group --build pkgroot example-app_1.2.0_amd64.deb`. Check: `lintian example-app_1.2.0_amd64.deb`.
(Package names shown are examples; resolve real dependencies with `dpkg-shlibdeps` or `ldd` on the baseline distro.)

## .rpm (`example-app.spec`)

```spec
Name:           example-app
Version:        1.2.0
Release:        1%{?dist}
Summary:        One-line summary
License:        Proprietary
Source0:        app-1.2.0-linux-x86_64.tar.gz
%description
Longer description.
%prep
%setup -q -n app
%install
install -Dm755 app-binary %{buildroot}%{_bindir}/app-binary
install -Dm644 com.example.App.desktop %{buildroot}%{_datadir}/applications/com.example.App.desktop
install -Dm644 icon.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/com.example.App.svg
%files
%{_bindir}/app-binary
%{_datadir}/applications/com.example.App.desktop
%{_datadir}/icons/hicolor/scalable/apps/com.example.App.svg
```
Build: `rpmbuild -bb example-app.spec` (in a `fedora:45` container). Check: `rpmlint`. Sign: `rpmsign --addsign`.

## Signed apt repo (client side)

```bash
sudo install -d -m 0755 /etc/apt/keyrings
curl -fsSL https://<host>/key.asc | sudo gpg --dearmor -o /etc/apt/keyrings/example.gpg
echo "deb [signed-by=/etc/apt/keyrings/example.gpg] https://<host>/apt stable main" | sudo tee /etc/apt/sources.list.d/example.list
```
Use `signed-by`; never `apt-key` (deprecated) or `[trusted=yes]`.

## CI matrix (GitHub Actions)

```yaml
strategy:
  matrix:
    include:
      - { runner: ubuntu-24.04,     arch: x86_64 }
      - { runner: ubuntu-24.04-arm, arch: aarch64 }
runs-on: ${{ matrix.runner }}
```
Build .rpm in `container: fedora:45` on the same runners. Upload artifacts; publish only after approval.
