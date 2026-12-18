# Entitlements: start minimal, add only with proof

Hardened runtime (`codesign --options runtime`) is required for notarization. Entitlements are *exceptions* to it. Each one you add widens the attack surface, so add one only after a crash or log proves it is needed, and note why in `AGENTS.md`.

## Minimal sets

| App type | Entitlements | Why |
|---|---|---|
| Native SwiftUI/AppKit, no plugins | none | Hardened runtime defaults are fine |
| Electron | `com.apple.security.cs.allow-jit` | V8 JIT. Older guides also add `allow-unsigned-executable-memory`; try without it first |
| Tauri (WKWebView) | usually none | WebKit is a system framework |
| Bundled Python / interpreters loading unsigned extension modules | sign every `.so`/`.dylib` instead of adding `disable-library-validation` | Library validation is a key protection |
| Uses camera / mic | `com.apple.security.device.camera` / `.audio-input` + Info.plist usage string | Hardened runtime blocks these by default |
| Apple Events automation of other apps | `com.apple.security.automation.apple-events` + `NSAppleEventsUsageDescription` | |

Example `app.entitlements` for Electron:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>com.apple.security.cs.allow-jit</key><true/>
</dict></plist>
```

## App Sandbox (Mac App Store, optional for direct)

- Required for the Mac App Store: `com.apple.security.app-sandbox = true`.
- File access: `com.apple.security.files.user-selected.read-write` + open/save panels. To reopen files later, store **security-scoped bookmarks**.
- Network: `com.apple.security.network.client` (outgoing), `.network.server` (listening).
- Printing: `com.apple.security.print`.
- Helpers inside a sandboxed app need `com.apple.security.inherit` along with `app-sandbox`.

## Signing order (scripted builds)

1. All `.dylib`, `.so`, `.node` native modules, nested executables.
2. Frameworks (`Contents/Frameworks/*.framework`).
3. Helper apps (`Contents/Frameworks/*Helper*.app`), each with its own entitlements.
4. The main app.
5. The DMG/PKG.

Find unsigned Mach-O files:
```bash
find App.app -type f -perm +111 -exec sh -c 'file "$1" | grep -q Mach-O && ! codesign -v "$1" 2>/dev/null && echo "UNSIGNED: $1"' _ {} \;
```

## Inspect

```bash
codesign -dv --verbose=4 App.app          # flags=0x10000(runtime), TeamIdentifier, Timestamp
codesign -d --entitlements - --xml App.app # actual entitlements
```
