# Desktop integration

## Desktop entry (`com.example.App.desktop`)

```ini
[Desktop Entry]
Type=Application
Name=Example App
GenericName=Invoice Manager
Comment=Create and print invoices offline
Exec=app-binary %U
Icon=com.example.App
Terminal=false
Categories=Office;Finance;
Keywords=invoice;billing;
MimeType=application/x-example-project;
StartupNotify=true
StartupWMClass=com.example.App
```
- `Icon` is the icon *name*, not a path (works for Flatpak, deb, rpm). AppImage tools copy it.
- `Categories` must use registered main categories (freedesktop menu spec) or validation fails.
- Validate: `desktop-file-validate com.example.App.desktop`.

## AppStream metainfo (`com.example.App.metainfo.xml`)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<component type="desktop-application">
  <id>com.example.App</id>
  <name>Example App</name>
  <summary>Create and print invoices offline</summary>
  <metadata_license>CC0-1.0</metadata_license>
  <project_license>LicenseRef-proprietary</project_license>
  <developer id="com.example"><name>Example Vendor</name></developer>
  <description><p>What it does, in two or three sentences.</p></description>
  <launchable type="desktop-id">com.example.App.desktop</launchable>
  <url type="homepage">https://example.com</url>
  <screenshots>
    <screenshot type="default"><image>https://example.com/shot1.png</image><caption>Main window</caption></screenshot>
  </screenshots>
  <content_rating type="oars-1.1"/>
  <releases><release version="1.2.0" date="2026-12-18"><description><p>Changes.</p></description></release></releases>
</component>
```
Validate: `appstreamcli validate --pedantic com.example.App.metainfo.xml`. Software centers (GNOME Software, KDE Discover) and Flathub read this.

## Icons

- Ship scalable SVG plus PNG 128, 256, 512 under `share/icons/hicolor/<size>/apps/com.example.App.png`.
- Flathub requires at least a 128×128 PNG or an SVG; check current Flathub quality guidelines (icon contrast, no baked-in shadows).

## MIME types / file associations

`share/mime/packages/com.example.App.xml`:
```xml
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="application/x-example-project">
    <comment>Example project</comment>
    <glob pattern="*.exproj"/>
  </mime-type>
</mime-info>
```
deb/rpm triggers run `update-mime-database`; Flatpak exports it automatically.

## XDG paths

| What | Env var | Default |
|---|---|---|
| Config | `XDG_CONFIG_HOME` | `~/.config/<app>` |
| Data (DB, files) | `XDG_DATA_HOME` | `~/.local/share/<app>` |
| Cache | `XDG_CACHE_HOME` | `~/.cache/<app>` |
| State/logs | `XDG_STATE_HOME` | `~/.local/state/<app>` |

Inside Flatpak these point into `~/.var/app/com.example.App/`; use the env vars, don't hard-code.

## Wayland checklist

- GNOME and Fedora default to Wayland; Ubuntu too. Test a Wayland session first.
- Apps can't position windows absolutely or grab global hotkeys without the portal (GlobalShortcuts portal).
- Screenshots/screen sharing use the ScreenCast portal + PipeWire.
- Set the app ID (GTK `application-id`, Qt `QGuiApplication::setDesktopFileName`, Electron/Tauri config) to match the desktop file so the dock shows the right icon.
- Tray icons: GNOME has no tray without an extension; don't hide core features behind a tray icon.
