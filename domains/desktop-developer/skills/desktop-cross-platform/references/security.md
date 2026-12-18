# Desktop security baseline

## Electron (from the official security checklist; review all items)

1. Load only secure content (HTTPS, no mixed content).
2. Don't enable Node.js integration for remote content (`nodeIntegration: false`, the default).
3. Keep context isolation on (`contextIsolation: true`, default). Note: `nodeIntegration: true` disables it.
4. Keep the process sandbox on (default since Electron 20; enforce with `app.enableSandbox()`).
5. Handle permission requests from remote content (`session.setPermissionRequestHandler`, deny by default).
6. Don't disable `webSecurity`.
7. Define a Content Security Policy.
8. Don't enable `allowRunningInsecureContent`.
9. Don't enable experimental features / `enableBlinkFeatures`.
10. Don't use `allowpopups` on `<webview>`; prefer not to use `<webview>`.
11. Verify `<webview>` options before creation (`will-attach-webview`).
12. Limit navigation (`will-navigate` handler; allow-list origins).
13. Limit new windows (`setWindowOpenHandler` → `{ action: 'deny' }` by default).
14. Don't call `shell.openExternal` with untrusted content.
15. Use a current Electron version.
16. Validate the `sender` of every IPC message.
17. Avoid the `file://` protocol; serve app files via a custom protocol (`protocol.handle`).
18. Check which fuses you can change.
19. Don't expose Electron APIs to untrusted web content.

### Preload pattern

```ts
// preload.ts
import { contextBridge, ipcRenderer } from 'electron';
contextBridge.exposeInMainWorld('api', {
  saveInvoice: (data: { id: string; total: number }) => ipcRenderer.invoke('invoice:save', data),
});
// main.ts
ipcMain.handle('invoice:save', (event, data) => {
  if (new URL(event.senderFrame.url).origin !== 'app://local') throw new Error('bad sender');
  if (typeof data?.id !== 'string' || !Number.isFinite(data?.total)) throw new Error('bad input');
  return db.saveInvoice(data);
});
```

### CSP (packaged app files)

```html
<meta http-equiv="Content-Security-Policy"
  content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self' https://api.example.com; object-src 'none'; base-uri 'none'; frame-ancestors 'none'">
```

### Fuses (electron-builder `electronFuses` or Forge `FusesPlugin`)

```js
// forge.config.js plugins
new FusesPlugin({
  version: FuseVersion.V1,
  [FuseV1Options.RunAsNode]: false,
  [FuseV1Options.EnableCookieEncryption]: true,
  [FuseV1Options.EnableNodeOptionsEnvironmentVariable]: false,
  [FuseV1Options.EnableNodeCliInspectArguments]: false,
  [FuseV1Options.EnableEmbeddedAsarIntegrityValidation]: true,
  [FuseV1Options.OnlyLoadAppFromAsar]: true,
})
```
- `RunAsNode: false` breaks `child_process.fork()` from main; use `utilityProcess.fork()`.
- Flip fuses before code signing. On macOS with Electron 41+, ASAR integrity also checks Info.plist hashes; let the packager handle it.
- Use `strictlyRequireAllFuses` (in `@electron/fuses`) so new fuses in later Electron versions fail the build until you decide.

## Tauri 2

- **Capabilities** (`src-tauri/capabilities/*.json`) bind permissions to windows:
```json
{
  "$schema": "../gen/schemas/desktop-schema.json",
  "identifier": "main-capability",
  "windows": ["main"],
  "permissions": [
    "core:default",
    "dialog:allow-open",
    "updater:default",
    { "identifier": "fs:allow-read-text-file", "allow": [{ "path": "$APPDATA/**" }] }
  ]
}
```
- By default the IPC is available only to bundled code; `remote.urls` opens commands to remote origins: avoid, or list exact origins.
- On Linux and Android Tauri can't tell an embedded iframe from the window: don't embed untrusted iframes in privileged windows.
- Platform-specific capabilities: `"platforms": ["macOS", "windows"]`.
- Your own `#[tauri::command]`s are allowed for all windows unless restricted (`AppManifest::commands` in build script). Validate inputs in Rust; return typed errors.
- CSP in `tauri.conf.json` → `app.security.csp`; Tauri injects nonces/hashes for bundled scripts. Never set `csp: null` in production.
- Keep `dangerousInsecureTransportProtocol` off for the updater (TLS is enforced in production).

## Both

- No secrets in the bundle. Use OS keychain (Electron `safeStorage`, Tauri `stronghold` or OS keyring crate) for user tokens.
- Dependencies: `npm audit --omit=dev`, `cargo audit`; pin and review updates.
- Log without personal data; crash reports opt-in.
- OWASP ASVS (V1 architecture, V5 validation, V14 config) is a good review frame for the IPC layer.
