---
name: desktop-cross-platform
description: Plans, builds and releases one desktop app for Windows, macOS and Linux with Tauri 2 or Electron. Gives a decision guide (Tauri vs Electron vs native), secure defaults (Electron contextIsolation, sandbox, fuses, CSP; Tauri capabilities and permissions), signed auto-updates, a CI build matrix for all three OSes, and release checks. Use when the user says "desktop app for Windows and Mac", "cross-platform desktop", "Tauri or Electron?", "wrap my web app as a desktop app", "add auto-update", "build installers in CI", or asks to harden or audit an Electron/Tauri app.
license: MIT
metadata:
  author: Fruit Labs
  domain: desktop-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Cross-platform desktop app (Tauri 2 / Electron)

You get one codebase that ships signed installers for Windows, macOS and Linux from CI, updates itself over a signed HTTPS channel, and passes the framework's security checklist. The UI is a web front end (React/Svelte/Vue) with a small, audited bridge to native code. The result meets WCAG 2.2 AA, starts fast, and each platform build passes its OS checks (see `desktop-windows-app`, `desktop-macos-app`, `desktop-linux-app`).

## Intake

1. **Starting point:** new app, existing web app, or existing Electron app? Default: **new → Tauri 2**; existing Electron app → keep Electron and harden it.
2. **Native needs:** heavy Node ecosystem (native npm modules, Puppeteer-like Chromium features), consistent Chromium rendering everywhere, or small download and low memory? Default: **small + low memory → Tauri**. Decision guide below.
3. **Platforms and arch:** Default: **Windows x64, macOS arm64 (universal if Intel users), Linux x86_64 (deb + AppImage)**; add Arm64 Windows/Linux on request.
4. **Updates:** Default: **built-in updater** (Tauri updater plugin / electron-updater) with static JSON/YAML on an HTTPS host or GitHub Releases.
5. **Mobile later?** Tauri 2 also targets iOS/Android; if mobile is planned, note it, but keep desktop first.
6. **Offline data:** Default: **SQLite** in the OS app-data folder (Tauri `sql` plugin or Rust `rusqlite`; Electron `better-sqlite3` in the main process).

### Tauri vs Electron decision guide

| Factor | Tauri 2 | Electron |
|---|---|---|
| Engine | System webview: WebView2 (Windows), WKWebView (macOS), WebKitGTK (Linux) | Bundled Chromium + Node.js |
| Installer size / RAM | Small (often a few MB installer); lower RAM | Large (~80–150 MB installed is common); higher RAM |
| Rendering consistency | Differs per OS webview; test Safari/WebKit quirks | Identical everywhere |
| Back-end language | Rust (plugins for fs, sql, updater, dialog, shell…) | JavaScript/TypeScript (Node) |
| Security model | Capabilities + permissions per window, deny-by-design for plugins | Your responsibility: contextIsolation, sandbox, fuses, IPC validation |
| Ecosystem | Smaller, growing | Huge; many mature apps |
| Mobile | iOS/Android targets | No |

**Pick Tauri when** size, memory and a tight security surface matter, and the team can write a little Rust. **Pick Electron when** you need Chromium-specific APIs, Node native modules, or pixel-identical rendering, or you already have an Electron codebase. **Pick native** (`desktop-windows-app` / `desktop-macos-app`) when it's one OS and deep OS integration matters.

## Output levels

- `quick`: decision + scaffold + one local build per OS available.
- `standard` (default): scaffold, security baseline, updater, CI matrix producing signed artifacts for all three OSes, release checklist.
- `detailed`: plus crash reporting, SQLite with migrations, deep links/file associations, E2E tests (WebDriver/Playwright), accessibility audit.
- `expert`: plus Arm64 everywhere, staged rollouts, delta updates, security review against Electron's checklist / Tauri's security docs, store submissions (Microsoft Store, Mac App Store, Flathub).
- Audience: `beginner` explains each piece; `pro` gives config only; `client-ready` adds a bullet release report.

## Workflow

1. **Project memory.** Read/create `AGENTS.md` (framework + version, app ID, build/run/release commands, signing env var names, update URL) and `MEMORY.md`.
2. **Scaffold.**
   - Tauri: `npm create tauri-app@latest` (pick front end), then `npm run tauri dev`. Current line: Tauri 2.13.x (Dec 2026).
   - Electron: Electron Forge (`npm init electron-app@latest`) for the official toolchain, or electron-builder when you need its built-in auto-update, publishing and signing. Electron major releases ship every 8 weeks and only the latest three majors get security fixes; current stable was 45.x on the last check.
3. **Security baseline before features.** See `references/security.md`. Run `python3 scripts/desktop_security_scan.py <repo>` and fix every HIGH finding.
   - Electron: `contextIsolation: true`, `sandbox: true`, `nodeIntegration: false`, a narrow `contextBridge` API, validate IPC senders and arguments, CSP, `setWindowOpenHandler` deny by default, flip fuses (`RunAsNode` off, `OnlyLoadAppFromAsar` on, `EnableEmbeddedAsarIntegrityValidation` on, `EnableCookieEncryption` on, `EnableNodeOptionsEnvironmentVariable` off, `EnableNodeCliInspectArguments` off).
   - Tauri: one capability file per window in `src-tauri/capabilities/`, only the permissions used (no `fs:default` with broad scopes), strict CSP in `tauri.conf.json`, no remote URLs in capabilities unless required.
4. **UI rules.** Mobile-first responsive layout (windows get resized narrow), one spinner component for every async state, keyboard navigation and visible focus, system dark mode, native menus (macOS app menu, Windows/Linux in-window).
5. **Data.** App-data folder from the framework (`app.getPath('userData')`, Tauri `appDataDir()`), SQLite with versioned migrations and backup before migration.
6. **Updater.** See `references/updates-and-ci.md`.
   - Tauri: `tauri signer generate -w ~/.tauri/app.key`, public key in `plugins.updater.pubkey`, `bundle.createUpdaterArtifacts: true`, endpoint HTTPS `latest.json`, `updater:default` permission. Private key only in CI secrets (`TAURI_SIGNING_PRIVATE_KEY`, `TAURI_SIGNING_PRIVATE_KEY_PASSWORD`).
   - Electron: electron-updater with GitHub Releases or a generic HTTPS provider; code signing on macOS is required for updates to apply.
7. **CI matrix.** GitHub Actions: `windows-latest`, `macos-latest`, `ubuntu-24.04` (+ `ubuntu-24.04-arm`, `windows-11-arm` if needed). Tauri: `tauri-apps/tauri-action`; Electron: `electron-builder --publish never` then upload. Sign in CI per OS skill. Template in reference.
8. **Show it locally.** Run the release build on each OS (VMs are fine), demo to the user, get approval. Don't publish a release draft until approved.
9. **Release.** Publish artifacts + update manifest on an HTTPS host with valid SSL; test update from the previous version on each OS. Report as bullets.
10. **Update `MEMORY.md`.**

## Quality bar

- [ ] Security scan script: zero HIGH findings; Electron security checklist items 1–20 reviewed (`references/security.md`), or Tauri capabilities minimal.
- [ ] Electron: fuses verified with `npx @electron/fuses read --app <path>`; Electron within the 3 supported majors.
- [ ] Tauri: CSP set (not `null`); every plugin permission in capabilities is used by the code.
- [ ] Updates signed (Tauri minisign key / OS code signing for electron-updater), served over HTTPS only, tested N-1 → N on all OSes.
- [ ] Windows: `signtool verify /pa` passes. macOS: notarized and stapled, `spctl` accepted. Linux: desktop file validates, glibc baseline met.
- [ ] Cold start to interactive under 2 s on a mid-range laptop (measure, record in `MEMORY.md`).
- [ ] WCAG 2.2 AA: keyboard-only use, focus visible (2.4.11), target size ≥ 24×24 px (2.5.8), 4.5:1 contrast, screen reader labels; tested with Narrator/VoiceOver/Orca on at least one OS each release.
- [ ] Works offline for core features; network errors shown with retry, not blank screens.
- [ ] Deep links / file associations registered per OS if used.
- [ ] No secrets in the bundle (`.env` excluded; API keys belong on a server).

## Common mistakes

- **Shipping secrets in the app.** Anything in the bundle is readable (asar is an archive, not encryption). Fix: call your own HTTPS backend; keep keys server-side.
- **Exposing `ipcRenderer` or whole Node modules via `contextBridge`.** Gives XSS full system access. Fix: expose named functions with validated arguments.
- **Loading remote content in a privileged window.** Fix: separate unprivileged window/`WebContentsView`, no preload powers, strict `setWindowOpenHandler` and `will-navigate` checks.
- **`shell.openExternal(url)` with untrusted URLs.** Can launch arbitrary protocols. Fix: allow only `https:` (and `mailto:` if needed).
- **Tauri: granting `fs:default` with `$HOME/**` scope** "to make it work". Fix: scope to `$APPDATA/**` or user-picked paths via the dialog plugin.
- **Webview differences (Tauri).** CSS/JS works in Chrome dev but breaks in WKWebView/WebKitGTK. Fix: test on each OS early; avoid Chromium-only APIs; check caniuse for Safari.
- **Linux WebKitGTK missing on the build host / users' machines.** Fix: build in the baseline container; .deb/.rpm declare `libwebkit2gtk-4.1` dependency; AppImage bundles it.
- **Flipping Electron fuses after signing.** Breaks the signature. Fix: flip in the packager hook (electron-builder/Forge plugin) before signing.
- **Updater private key lost.** Users can never update again (Tauri). Fix: back up the key in the team's secret manager; record where in `AGENTS.md`.
- **Staying on an old Electron.** Only the latest three majors get security patches. Fix: schedule upgrades every 8–16 weeks.

## Verify before done

```bash
python3 scripts/desktop_security_scan.py /path/to/project      # zero HIGH
npx @electron/fuses read --app dist/mac-arm64/App.app           # Electron only
```
Then the OS checks from the three OS skills on each artifact, an update test (install N-1, publish N to a staging channel, confirm update applies and data survives), and a keyboard-only run through the main flow. Paste outputs into the release notes and `MEMORY.md`.

## Handover

- Installers per OS + update manifest (`latest.json` / `latest*.yml`) + `SHA256SUMS`.
- CI workflow, signing setup notes, updater key location (secret manager name, never the key).
- `AGENTS.md`: framework version, commands, env var names (`TAURI_SIGNING_PRIVATE_KEY`, `APPLE_API_KEY_ID`, `AZURE_CLIENT_ID`, `CSC_LINK`…), supported OS list.
- `MEMORY.md`: release state, measured start time, open issues.
- Release report as bullets: what, where (URLs), version + commit, what's left.

## Examples

1. "Tauri or Electron for our inventory app that must run on old Windows laptops and Macs?" → decision table applied (RAM, size, webview), recommendation with risks, scaffold plan.
2. "Wrap our React dashboard as a desktop app with auto-update." → Tauri 2 project, capabilities for one window, updater with signed `latest.json`, CI matrix, release checklist.
3. "Security-review our Electron app." → scan output, checklist of findings (HIGH/MED/LOW) with code fixes, fuses config, CSP, IPC validation patches.
4. "Set up GitHub Actions to build Windows, Mac and Linux installers." → matrix workflow with signing secrets per OS, artifacts uploaded as a draft release awaiting approval.

## References

- `references/security.md`: Electron checklist distilled, fuses config, IPC patterns; Tauri capabilities, CSP, scopes. Read at step 3 and for audits.
- `references/updates-and-ci.md`: Tauri updater config and `latest.json`; electron-updater config; GitHub Actions matrix. Read at steps 6–7.
- `references/sources.md`: docs and versions checked 2026-12-18.
- `scripts/desktop_security_scan.py`: read-only static scan of an Electron/Tauri repo for risky settings.
