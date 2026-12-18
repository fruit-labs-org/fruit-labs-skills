---
name: desktop-macos-app
description: Builds, signs, notarizes and ships a macOS desktop app that opens cleanly through Gatekeeper on Apple silicon. Covers SwiftUI/AppKit or wrapped (Tauri, Electron, Qt) apps, Developer ID signing, hardened runtime and entitlements, xcrun notarytool, stapling, universal or arm64 binaries, DMG/PKG packaging, Sparkle auto-updates, and the Mac App Store vs direct-download decision. Use when the user asks to "make a Mac app", "sign and notarize", fix "app is damaged / can't be opened", "Apple could not verify", ship a DMG, add auto-update, or publish to the Mac App Store.
license: MIT
metadata:
  author: Fruit Labs
  domain: desktop-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# macOS app: build, sign, notarize, ship

You get a Mac app that a user downloads, double-clicks and runs with no Gatekeeper warning: signed with a Developer ID certificate, hardened runtime on, notarized by Apple, ticket stapled, packaged as a DMG (or PKG), native on Apple silicon, with a signed update channel. The result passes `spctl --assess`, `codesign --verify --strict` and `stapler validate`, and follows the Apple HIG for menus, windows and settings.

## Intake

Ask only what changes the result. Defaults apply when the user says "you decide".

1. **Distribution:** direct download, Mac App Store, or both? Default: **direct download (Developer ID + notarization)**. Pick the App Store only if they need its discovery or in-app purchase, and accept the sandbox.
2. **Stack:** native (SwiftUI/AppKit), Tauri, Electron, Qt? Default: **SwiftUI** for a Mac-only app; see `desktop-cross-platform` if it must also run on Windows/Linux.
3. **Minimum macOS:** Default: **macOS 14 Sonoma**, arm64 only. Add an x86_64 slice (universal) only if Intel Macs are in the audience; macOS 26 Tahoe is the last release for Intel Macs.
4. **Auto-update:** Default: **Sparkle 2** for direct download; the App Store updates itself.
5. **Apple Developer account:** do they have one with a "Developer ID Application" certificate? Default: assume **yes**, with an App Store Connect API key for notarization in CI.
6. **Data:** where does app data live? Default: `~/Library/Application Support/<bundle-id>/` with SQLite; never write inside the `.app` bundle.

## Output levels

- `quick`: signed + notarized + stapled `.app` in a DMG, the verification output, one-line release note.
- `standard` (default): the above plus a repeatable `release.sh` (build, sign, notarize, staple, verify), entitlements file, Sparkle appcast, `AGENTS.md` release section.
- `detailed`: plus a CI workflow (GitHub Actions macOS runner) with secrets, universal build if needed, crash reporting, privacy manifest review.
- `expert`: plus Mac App Store track (sandbox entitlements, TestFlight for Mac, App Review notes), delta updates, MDM-friendly PKG.
- Audience: `beginner` explains each Apple term once; `pro` gives commands only; `client-ready` adds a plain release report (bullets: what, where, version, what's left).

## Workflow

1. **Project memory.** Read or create `AGENTS.md` (bundle ID, team ID name only, signing identity name, notary profile name, build commands) and `MEMORY.md` (state, next steps). Never put passwords or keys in them; name the env vars.
2. **Pick architecture.** `arm64` only unless Intel users matter. Universal: Xcode `ARCHS="arm64 x86_64"`, `ONLY_ACTIVE_ARCH=NO` for release; Rust/Tauri `--target universal-apple-darwin`; Electron `--universal`. Check with `lipo -archs Path.app/Contents/MacOS/<bin>`.
3. **Credentials (once per machine).**
   - Certificate: "Developer ID Application" (apps/DMGs) and "Developer ID Installer" (PKGs) in the login keychain. List with `security find-identity -v -p codesigning`.
   - Notary profile: `xcrun notarytool store-credentials "<profile>" --key AuthKey_<KEYID>.p8 --key-id <KEYID> --issuer <ISSUER_ID>` (App Store Connect API key; preferred over Apple ID + app-specific password). Store in the **login** keychain; parallel CI jobs sharing an iCloud-keychain profile fail with "No Keychain password item found".
4. **Entitlements.** Start from the minimum (`references/entitlements.md`). Hardened runtime is mandatory for notarization. Add exceptions only when a crash proves they're needed, e.g. Electron/JIT needs `com.apple.security.cs.allow-jit`; never add `disable-library-validation` "just in case".
5. **Build and sign inside-out.** Sign every nested binary, framework, helper and `.dylib` first, then the app. Xcode does this when you Archive → "Developer ID". For scripted builds:
   `codesign --force --options runtime --timestamp --entitlements app.entitlements --sign "Developer ID Application: <Team> (<TEAMID>)" Path.app`
   Avoid `--deep` for signing (it applies one set of entitlements to everything); use it only for verifying.
6. **Show it locally first.** Run the release build on a clean user account or VM, show the user the UI (windows, menus, dark mode, a spinner on every async load), and get approval before notarizing a release candidate.
7. **Package.** DMG for drag-to-Applications (`hdiutil create -volname "<App>" -srcfolder dist/ -ov -format UDZO <App>.dmg`, or `create-dmg` for a background and Applications alias). PKG only if you install system pieces: `productbuild --sign "Developer ID Installer: …"`. Sign the DMG too: `codesign --timestamp --sign "Developer ID Application: …" <App>.dmg`.
8. **Notarize.** `xcrun notarytool submit <App>.dmg --keychain-profile "<profile>" --wait`. On "Invalid", read the log: `xcrun notarytool log <submission-id> --keychain-profile "<profile>"`. Typical time: minutes; occasionally much longer.
9. **Staple.** `xcrun stapler staple <App>.dmg` (and the `.app` if shipped as zip: staple the app, then re-zip with `ditto -c -k --keepParent`). You cannot staple a bare zip.
10. **Verify** with `scripts/verify_mac_release.sh <App>.app [<App>.dmg]` (see below). All checks must pass.
11. **Updates (direct).** Sparkle 2: generate EdDSA keys with `generate_keys` (private key stays in the keychain or CI secret), put `SUPublicEDKey` and `SUFeedURL` (HTTPS only) in Info.plist, publish with `generate_appcast <updates-folder>`. Don't pass the private key on the command line (`-s` is deprecated). See `references/updates-and-store.md`.
12. **Release only after approval.** Upload DMG + appcast to the HTTPS host (the domain must have valid SSL), then report as bullets: what, where (URL), version/build, commit, what's left.
13. **Update `MEMORY.md`** after each step that works.

## Quality bar

- [ ] `codesign --verify --deep --strict --verbose=2 App.app` passes with no errors.
- [ ] `codesign -d --entitlements - App.app` shows only entitlements you can justify; hardened runtime flag (`runtime`) present in `codesign -dv` output.
- [ ] `spctl --assess --type execute -vv App.app` says `accepted`, `source=Notarized Developer ID`.
- [ ] `xcrun stapler validate App.app` (and the DMG) succeeds.
- [ ] `lipo -archs` matches the intake decision (arm64, or arm64 + x86_64).
- [ ] Every timestamp is secure (`--timestamp`); signing identity is Developer ID, not "Apple Development".
- [ ] App writes only to `~/Library/Application Support`, `Caches`, `Preferences` or user-chosen locations; nothing inside the bundle.
- [ ] Apple HIG: standard menu bar (App, File, Edit, Window, Help), ⌘, opens Settings, ⌘Q quits, window state restored, dark mode and Dynamic Type respected.
- [ ] Accessibility: every control has a VoiceOver label; full keyboard navigation; contrast meets WCAG 2.2 AA (4.5:1 text).
- [ ] Sparkle feed and downloads are HTTPS on a domain with a valid certificate; updates are EdDSA-signed.
- [ ] Privacy: usage-description strings (`NSCameraUsageDescription`, etc.) for every protected resource touched; privacy manifest if required SDK APIs are used.
- [ ] Tested on a clean account that never had the app: download in a browser (quarantine flag set), open, no warning.

## Common mistakes

- **"App is damaged and can't be opened."** Usually a broken signature after modifying the bundle post-signing (editing Info.plist, flipping Electron fuses, copying with `cp` that drops xattrs). Fix: re-sign after the last change, copy with `ditto`, verify with `codesign --verify --strict`. Never tell users to run `xattr -cr` or disable Gatekeeper.
- **Notarization "Invalid".** Missing `--options runtime`, missing `--timestamp`, an unsigned nested binary (often in `node_modules` or a Python wheel), or signed with a development cert. Fix: read `notarytool log`, sign the listed paths, resubmit.
- **Testing only on the build Mac.** Locally built apps have no quarantine attribute, so Gatekeeper never runs. Fix: download the DMG through a browser on another account or VM.
- **Signing with `--deep`.** Gives helpers the main app's entitlements and hides ordering bugs. Fix: sign inside-out explicitly.
- **Stapling the zip.** Fails. Staple the `.app`/DMG/PKG.
- **Universal binary with one slice unsigned or a dependency arm64-only.** Fix: `lipo -archs` on every Mach-O inside, not just the main executable.
- **Hard-coded Intel assumptions** (Homebrew at `/usr/local`, x86 helper tools). Apple silicon Homebrew is `/opt/homebrew`; Rosetta 2 is being phased out after macOS 27, so x86-only helpers are a time bomb.
- **App Store rejection for sandbox.** Direct-download apps often read arbitrary paths; under the sandbox they need user-selected file access and security-scoped bookmarks. Decide the channel before architecture.
- **Sparkle feed over HTTP or private key committed.** Fix: HTTPS only, key in keychain/CI secret, rotate if leaked.

## Verify before done

Run and paste the output:
```bash
bash scripts/verify_mac_release.sh dist/<App>.app dist/<App>.dmg
```
It runs `codesign --verify --deep --strict`, prints entitlements and architectures, `spctl --assess` for the app (and `--type open --context context:primary-signature` for the DMG), and `stapler validate`. Then: download the DMG over HTTPS on a clean account, open it, confirm no warning, check that an update from the previous version installs through Sparkle.

## Handover

- Signed, notarized, stapled DMG (and PKG if used), with SHA-256 checksums.
- `release.sh` and/or CI workflow; `app.entitlements`; `ExportOptions.plist` if Xcode.
- `AGENTS.md` release section: identity names, notary profile name, env var names (`APPLE_API_KEY_ID`, `APPLE_API_ISSUER`, `APPLE_API_KEY_PATH`, `SPARKLE_PRIVATE_KEY`), where secrets live.
- `MEMORY.md` updated: version shipped, known issues, next steps.
- Release report as bullets: what, where (URL), version + commit, what's left.

## Examples

1. "Sign and notarize my Electron app for Mac and make a DMG." → entitlements with `allow-jit`, inside-out signing via electron-builder config, notarytool profile, verified stapled DMG, verification output.
2. "Users get 'Apple could not verify this app is free of malware'." → diagnosis via `spctl -vv` and `notarytool history/log`, fix the missing notarization/staple, re-release, no Gatekeeper bypass advice.
3. "Add auto-update to my SwiftUI Mac app, direct download." → Sparkle 2 via SwiftPM, EdDSA keys, Info.plist keys, `generate_appcast` step in `release.sh`, HTTPS feed, tested upgrade path.
4. "Should I put this on the Mac App Store or sell it from my site?" → decision table (sandbox, review, updates, payments, audience) with a recommendation and the work each path needs.

## References

- `references/entitlements.md`: minimal entitlement sets for native, Electron, Tauri, Python-bundled apps; App Sandbox basics. Read at step 4.
- `references/updates-and-store.md`: Sparkle 2 setup, appcast, Mac App Store vs direct decision guide, TestFlight for Mac. Read at step 11 or when choosing distribution.
- `references/ci-notarization.md`: GitHub Actions job with a temporary keychain and API key. Read for `detailed`/`expert`.
- `references/sources.md`: official docs and the facts checked on 2026-12-18.
- `scripts/verify_mac_release.sh`: read-only release checks (no changes made to files).
