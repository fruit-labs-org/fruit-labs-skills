# Updates and distribution channel

## Mac App Store vs direct download

| Factor | Mac App Store | Direct (Developer ID + notarization) |
|---|---|---|
| Sandbox | Required | Optional |
| Review | Every version via App Review | None (notarization is automated malware scan, not review) |
| Updates | Store handles them | You ship them (Sparkle 2) |
| Payments | Apple IAP / paid app; Apple takes a commission | Your own (license keys, Paddle-style merchant, etc.) |
| System extensions, kernel-adjacent, arbitrary file access, other-app automation | Mostly blocked | Possible with entitlements + user consent |
| Discovery / trust | Store search, one-click install | Your marketing; DMG from your site |
| Enterprise / MDM | Volume purchase | PKG via MDM |

**Use the App Store when:** consumer app, sandbox-friendly, wants discovery and Apple-managed payments.
**Use direct when:** dev tools, automation, plugins, file-heavy pro tools, B2B with own licensing.
**Both:** possible, but maintain two build configs (sandbox on/off, Sparkle off in the Store build; Store forbids self-updaters).

## Sparkle 2 (direct download)

1. Add via Swift Package Manager: `https://github.com/sparkle-project/Sparkle` (2.x). Check the releases page for the current version before pinning.
2. Generate keys once: run `generate_keys` from the Sparkle distribution. It stores the private EdDSA key in the login keychain and prints the public key. For CI, export it (`generate_keys -x private.key`) into a secret, never into the repo.
3. Info.plist:
   - `SUFeedURL` = `https://updates.<domain>/appcast.xml` (HTTPS with a valid certificate)
   - `SUPublicEDKey` = the public key
   - optional `SUEnableAutomaticChecks` = YES
4. Each release: put the notarized, stapled DMG (or zip) in an `updates/` folder with the previous ones, run `generate_appcast updates/`. It writes signatures, and delta updates when older versions are present. Upload the folder.
5. Don't pass the private key with `-s` on the command line (deprecated since 2.2.2; it lands in shell history and process lists). Use the keychain or `--ed-key-file`.
6. Keep Sparkle current: 2.6.2 fixed a vulnerability that allowed replacing a signed update payload.
7. UI: "Check for Updates…" in the app menu; show progress with a spinner/progress bar, never a frozen window.

## TestFlight for Mac / App Store track

- Archive in Xcode → Distribute → App Store Connect. Or `xcodebuild -exportArchive` with `method = app-store-connect`.
- Provide App Review notes: demo account, how to reach each feature.
- Privacy "nutrition label" in App Store Connect must match the app's real data use.
- Treat the App Review Guidelines as the contract; never try to hide features from review.
