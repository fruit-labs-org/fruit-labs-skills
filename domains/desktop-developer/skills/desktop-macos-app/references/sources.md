# Sources (checked 2026-12-18)

- Apple: Customizing the notarization workflow (notarytool submit/--wait/--keychain-profile, stapler): https://developer.apple.com/documentation/security/customizing-the-notarization-workflow
- notarytool man page (store-credentials, profile names): https://keith.github.io/xcode-man-pages/notarytool.1.html
- Apple Developer Forums: "No Keychain password item found for profile" (use login keychain): https://developer.apple.com/forums/thread/710678
- Apple Developer Forums: stapling error 65: https://developer.apple.com/forums/thread/784649
- Sparkle: security and reliability (EdDSA, -s deprecation in 2.2.2): https://www.sparkle-project.org/documentation/security-and-reliability
- Sparkle: upgrading notes (sign_update, generate_appcast): https://sparkle-project.org/documentation/upgrading/
- Sparkle releases: https://github.com/sparkle-project/Sparkle/releases
- Sparkle 2.6.3 security discussion: https://github.com/sparkle-project/Sparkle/discussions/2551
- macOS Tahoe last release for Intel Macs: https://www.engadget.com/computing/macos-tahoe-is-the-end-of-the-line-for-intel-macs-113036626.html
- Rosetta 2 phase-out (warnings in 26.4; limited from macOS 28): https://www.macrumors.com/2026/02/16/macos-tahoe-26-4-rosetta-2-warnings and https://www.macrumors.com/2025/06/10/apple-to-phase-out-rosetta-2/
- Electron fuses re-signing note (Apple silicon ad-hoc signature): https://github.com/electron/fuses
- Apple Human Interface Guidelines: https://developer.apple.com/design/human-interface-guidelines/
- WCAG 2.2: https://www.w3.org/TR/WCAG22/

Not verified / check before relying on it:
- Exact current Sparkle version (a 2.11 beta was reported by a third-party changelog site only).
- What `macos-latest` maps to on GitHub Actions at the time you read this.
- Exact Rosetta 2 cut-off wording (sources differ between "after macOS 27" and "limited subset from macOS 28").
