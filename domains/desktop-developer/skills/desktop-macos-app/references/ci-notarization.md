# CI: sign and notarize on GitHub Actions

Secrets (names only; values live in the repo/org secret store):
- `MACOS_CERT_P12_BASE64`, `MACOS_CERT_PASSWORD`: Developer ID Application cert exported as .p12
- `APPLE_API_KEY_ID`, `APPLE_API_ISSUER`, `APPLE_API_KEY_P8_BASE64`: App Store Connect API key (role: Developer is enough for notarization)
- `KEYCHAIN_PASSWORD`: random per-run value is fine

```yaml
jobs:
  mac:
    runs-on: macos-latest   # Apple silicon runner; confirm current mapping in GitHub's runner docs
    steps:
      - uses: actions/checkout@v4
      - name: Import certificate into a temporary keychain
        env:
          P12: ${{ secrets.MACOS_CERT_P12_BASE64 }}
          P12_PW: ${{ secrets.MACOS_CERT_PASSWORD }}
          KC_PW: ${{ secrets.KEYCHAIN_PASSWORD }}
        run: |
          KC="$RUNNER_TEMP/build.keychain-db"
          echo "$P12" | base64 --decode > "$RUNNER_TEMP/cert.p12"
          security create-keychain -p "$KC_PW" "$KC"
          security set-keychain-settings -lut 21600 "$KC"
          security unlock-keychain -p "$KC_PW" "$KC"
          security import "$RUNNER_TEMP/cert.p12" -P "$P12_PW" -A -t cert -f pkcs12 -k "$KC"
          security set-key-partition-list -S apple-tool:,apple: -k "$KC_PW" "$KC"
          security list-keychains -d user -s "$KC" $(security list-keychains -d user | tr -d '"')
          rm "$RUNNER_TEMP/cert.p12"
      - name: Build and sign
        run: ./scripts/release.sh build-sign     # your script
      - name: Notarize and staple
        env:
          KEY_P8: ${{ secrets.APPLE_API_KEY_P8_BASE64 }}
        run: |
          echo "$KEY_P8" | base64 --decode > "$RUNNER_TEMP/AuthKey.p8"
          xcrun notarytool submit dist/App.dmg \
            --key "$RUNNER_TEMP/AuthKey.p8" \
            --key-id "${{ secrets.APPLE_API_KEY_ID }}" \
            --issuer "${{ secrets.APPLE_API_ISSUER }}" --wait
          xcrun stapler staple dist/App.dmg
          rm "$RUNNER_TEMP/AuthKey.p8"
      - name: Verify
        run: bash scripts/verify_mac_release.sh dist/App.app dist/App.dmg
```

Notes:
- `--wait` blocks until Accepted/Invalid. Fail the job on Invalid and print `notarytool log`.
- Electron (electron-builder) and Tauri can do signing + notarization themselves from env vars (`APPLE_API_KEY`, `APPLE_API_KEY_ID`, `APPLE_API_ISSUER`, or Tauri's `APPLE_SIGNING_IDENTITY`). Still run the verify script afterwards.
- Build artifacts on CI; release (upload, appcast) only after a human approves the build.
