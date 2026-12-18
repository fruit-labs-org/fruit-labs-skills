# Updates and CI

## Tauri updater

```bash
npm run tauri signer generate -- -w ~/.tauri/app.key   # back up the private key in the secret manager
```
`tauri.conf.json`:
```json
{
  "bundle": { "createUpdaterArtifacts": true },
  "plugins": {
    "updater": {
      "pubkey": "<contents of app.key.pub>",
      "endpoints": ["https://updates.example.com/{{target}}/{{arch}}/{{current_version}}/latest.json",
                    "https://updates.example.com/latest.json"],
      "windows": { "installMode": "passive" }
    }
  }
}
```
- `pubkey` is the key *content*, not a path. Endpoints are tried in order only on non-2xx.
- Capability: add `"updater:default"` (and `"process:allow-restart"` to relaunch).
- Build env: `TAURI_SIGNING_PRIVATE_KEY`, `TAURI_SIGNING_PRIVATE_KEY_PASSWORD` (exported in the shell/CI; `.env` files are not read).
- Static `latest.json`:
```json
{
  "version": "1.2.0",
  "notes": "Bug fixes",
  "pub_date": "2026-12-18T10:00:00Z",
  "platforms": {
    "windows-x86_64": { "url": "https://…/App_1.2.0_x64-setup.exe", "signature": "<contents of .sig>" },
    "darwin-aarch64": { "url": "https://…/App.app.tar.gz", "signature": "<contents of .sig>" },
    "linux-x86_64":   { "url": "https://…/App_1.2.0_amd64.AppImage", "signature": "<contents of .sig>" }
  }
}
```
- `installMode`: `passive` (default, small progress window), `basicUi`, `quiet` (not recommended).
- `tauri-apps/tauri-action` generates `latest.json` and uploads to a GitHub release.

## electron-updater (electron-builder)

```yaml
# electron-builder.yml
appId: com.example.app
publish:
  provider: generic            # or github
  url: https://updates.example.com/
mac:   { target: [dmg, zip], hardenedRuntime: true, notarize: true }
win:   { target: nsis }
linux: { target: [AppImage, deb] }
```
```ts
import { autoUpdater } from 'electron-updater';
autoUpdater.checkForUpdatesAndNotify();
```
- macOS auto-update needs the `zip` target and a signed app.
- Windows: NSIS target; signing via `win.azureSignOptions` (Artifact Signing) or `CSC_LINK`/`CSC_KEY_PASSWORD` / custom sign hook for HSMs (check electron-builder docs for the current option names).
- Staged rollout: `stagingPercentage` in `latest.yml`.

## GitHub Actions matrix (Tauri)

```yaml
name: release
on: { push: { tags: ['v*'] } }
jobs:
  build:
    strategy:
      fail-fast: false
      matrix:
        include:
          - { platform: macos-latest,  args: '--target universal-apple-darwin' }
          - { platform: windows-latest, args: '' }
          - { platform: ubuntu-24.04,  args: '' }
    runs-on: ${{ matrix.platform }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: lts/* }
      - uses: dtolnay/rust-toolchain@stable
        with: { targets: ${{ matrix.platform == 'macos-latest' && 'aarch64-apple-darwin,x86_64-apple-darwin' || '' }} }
      - if: matrix.platform == 'ubuntu-24.04'
        run: sudo apt-get update && sudo apt-get install -y libwebkit2gtk-4.1-dev libappindicator3-dev librsvg2-dev patchelf
      - run: npm ci
      - uses: tauri-apps/tauri-action@v0
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          TAURI_SIGNING_PRIVATE_KEY: ${{ secrets.TAURI_SIGNING_PRIVATE_KEY }}
          TAURI_SIGNING_PRIVATE_KEY_PASSWORD: ${{ secrets.TAURI_SIGNING_PRIVATE_KEY_PASSWORD }}
          APPLE_API_ISSUER: ${{ secrets.APPLE_API_ISSUER }}
          APPLE_API_KEY: ${{ secrets.APPLE_API_KEY_ID }}
          APPLE_API_KEY_PATH: ${{ runner.temp }}/AuthKey.p8   # write the .p8 from a secret in an earlier step
        with:
          tagName: ${{ github.ref_name }}
          releaseName: 'v__VERSION__'
          releaseDraft: true          # human approves before publishing
          args: ${{ matrix.args }}
```
- Check tauri-action's README for the current major tag and Apple env var names before use.
- `releaseDraft: true` enforces "release only after approval".
- Windows signing: configure `bundle.windows.signCommand` (e.g. calling signtool with Artifact Signing) in `tauri.conf.json`.
- Runner labels change; confirm current images in GitHub's runner docs (Windows images moved to VS 2026 in 2026; `ubuntu-26.04` images exist).
