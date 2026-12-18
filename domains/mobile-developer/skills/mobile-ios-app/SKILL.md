---
name: mobile-ios-app
description: Builds a native iPhone/iPad app with SwiftUI and Swift concurrency, from Xcode project to an archive that App Store Connect accepts. Covers architecture with Observation, SwiftData or a REST backend, privacy manifests and required-reason APIs, Sign in with Apple, push (APNs), accessibility (VoiceOver, Dynamic Type), Human Interface Guidelines, signing and TestFlight. Use when the user asks to "build an iOS app", "make a SwiftUI app", "iPhone app", "iPad app", "upload to TestFlight", "fix my provisioning profile", "ITMS-91053 missing privacy manifest" or "get ready for App Store review".
license: MIT
metadata:
  author: Fruit Labs
  domain: mobile-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# iOS app (SwiftUI)

You get a native SwiftUI app with a clean, testable architecture, built with the Xcode and SDK version App Store Connect currently requires, a complete privacy manifest, VoiceOver and Dynamic Type support, and a signed archive uploaded to TestFlight. The result follows Apple's Human Interface Guidelines and is prepared to pass App Review (Guidelines 2.1 completeness, 4.8 login, 5.1.1 data and account deletion).

## Intake

1. **iPhone only, or iPad too?** Default: iPhone first, iPad supported with adaptive layout (iPad screenshots then become mandatory).
2. **Minimum iOS?** Default: current major minus one (iOS 26 at the time of writing, with iOS 27 current) — gives Observation, SwiftData and recent SwiftUI APIs. Lower only if the market needs it.
3. **Data:** local only, iCloud sync, or own backend? Default: own REST backend + local cache; SwiftData for local-only apps.
4. **Accounts?** Default: Sign in with Apple + email; if any third-party/social login is offered, an equivalent privacy-focused option (Sign in with Apple) is needed (Guideline 4.8). In-app account deletion is mandatory (5.1.1(v)).
5. **Payments?** Digital goods/subscriptions → StoreKit 2 in-app purchase (Guideline 3.1.1). Physical goods/services → normal payment provider.
6. **Push notifications?** Default: APNs token-based auth (`.p8` key), ask for permission after the user sees value.
7. **Android too?** If yes within a year, consider `mobile-cross-platform-app` before starting.

## Output levels

| Level | You deliver |
|---|---|
| quick | SwiftUI prototype running in Simulator |
| standard (default) | Full app per intake, unit tests, privacy manifest, signed archive on TestFlight |
| detailed | + UI tests for critical flows, Instruments pass (Time Profiler, Leaks), accessibility audit, CI (xcodebuild or Xcode Cloud) |
| expert | + modular Swift packages per feature, widgets/App Intents, localisation, phased release plan, crash/metrics (MetricKit) |

Audience switch: `beginner` (explains Xcode clicks), `pro` (terse diffs), `client-ready` (handover doc + screenshots).

## Workflow

1. **Project memory.** Read/create `AGENTS.md`, `MEMORY.md`, `CLAUDE.md` (`@AGENTS.md`) at repo root; update `MEMORY.md` after each milestone.
2. **Toolchain.** Use the current Xcode release. App Store Connect has required Xcode 26 + iOS 26 SDK since 28 Apr 2026; Apple has announced iOS 27 SDK (Xcode 27) is required from April 2027. Check `xcodebuild -version` and Apple's "Upcoming requirements" page before starting.
3. **Create the project.** Xcode → App → SwiftUI, Swift 6 language mode (strict concurrency), bundle ID `com.<brand>.<app>`. Put feature code in local Swift packages once the app grows past ~10 screens. Keep config in `.xcconfig` files per configuration (Debug/Release), not in build settings UI.
4. **Architecture** (details in `references/swiftui-architecture.md`):
   - Views are small and stateless where possible.
   - `@Observable` model classes (Observation framework) per feature hold state and call services.
   - Services/repositories behind protocols for testing; `async/await` networking with `URLSession`; `Codable` models.
   - Navigation with `NavigationStack` + typed path; `TabView` for top-level sections.
5. **UI rules (HIG).**
   - Mobile-first: design for the smallest supported iPhone, then expand to iPad with size classes/`NavigationSplitView`.
   - Use system components and SF Symbols; respect safe areas; support Dark Mode.
   - Loading states use `ProgressView()` (spinner) consistently, plus empty (`ContentUnavailableView`) and error states with retry.
   - Dynamic Type: use text styles (`.font(.body)`), test at the largest accessibility size; VoiceOver labels on icon-only buttons; 44×44 pt minimum hit targets.
6. **Privacy.**
   - `PrivacyInfo.xcprivacy` in the app target: declare collected data types, tracking (`NSPrivacyTracking`), tracking domains and every required-reason API used (UserDefaults, file timestamps, system boot time, disk space, active keyboards) with an approved reason code.
   - Use SDK versions that ship their own privacy manifest and signature (Apple's listed SDKs).
   - Purpose strings (`NS…UsageDescription`) that explain the concrete benefit.
   - App Tracking Transparency prompt only if you track across apps/sites.
7. **Security.** Tokens in Keychain (`kSecAttrAccessibleAfterFirstUnlock`), never `UserDefaults`; ATS on (no arbitrary loads); no secrets in the bundle.
8. **Push.** Enable Push Notifications capability; register via `UIApplication.registerForRemoteNotifications()`; send from the server with APNs token auth (`APNS_KEY_ID`, `APNS_TEAM_ID`, key file path in env). See `mobile-cross-platform-app/references/push-notifications.md`.
9. **Tests.** Swift Testing (`@Test`) for models/services; XCUITest for sign-in and the main flow.
10. **Signing.** Automatic signing with the team's Apple Developer account for development; for CI use an App Store Connect API key (`ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_PATH`) with `xcodebuild -allowProvisioningUpdates`. Details in `references/signing-and-submission.md`.
11. **Demo before release.** Run the Release configuration on a real device (or TestFlight internal testing) and walk the user through it. Submit for review only after the user approves.
12. **Archive and upload.** `xcodebuild archive` → `xcodebuild -exportArchive` with `method app-store-connect` → upload (Xcode Organizer, `xcrun altool`, or Transporter). Then continue with `mobile-store-publishing`.

## Quality bar

- [ ] Built with the Xcode/SDK version App Store Connect currently requires (Xcode 26+ / iOS 26 SDK now; iOS 27 SDK from April 2027)
- [ ] `PrivacyInfo.xcprivacy` present; every required-reason API declared; upload produces no ITMS-91053/91061 warnings
- [ ] Privacy nutrition label answers match the manifest and real data flows
- [ ] Account deletion can be started in-app if accounts can be created (5.1.1(v))
- [ ] Equivalent login option offered when third-party/social login is used (4.8)
- [ ] Digital goods use StoreKit IAP (3.1.1); restore purchases works
- [ ] VoiceOver completes the main flow; all controls labelled; hit targets ≥ 44×44 pt
- [ ] Works at the largest Dynamic Type size without truncating key content
- [ ] Contrast ≥ 4.5:1 for body text (WCAG 2.2 AA) in Light and Dark mode
- [ ] Launch screen configured in Info.plist (required for iOS 27 SDK builds per Apple's notes)
- [ ] No placeholder content, broken links or crashes in the reviewer's path (2.1); demo account provided if login is required
- [ ] Tokens in Keychain; ATS exceptions none or justified
- [ ] Spinner for loading, empty and error states on every data screen

## Common mistakes

- **Missing required-reason entries from a dependency.** Upload is rejected or warned (ITMS-91053). Fix: update SDKs to versions with manifests; declare your own usage in the app's manifest; inspect the generated privacy report (Organizer → Generate Privacy Report).
- **Testing only Debug.** Release optimisation and different entitlements break things (push uses the production APNs environment). Fix: test a Release build via TestFlight before review.
- **Reviewer can't log in.** Most common avoidable rejection. Fix: demo account with sample data in App Review Information; note any hardware or region needs.
- **Asking for notifications/tracking on first launch.** Low opt-in, and purpose strings that say "we need access" get flagged. Fix: prime with an in-app explanation at the moment of value.
- **Main-actor violations under Swift 6.** Fix: mark UI models `@MainActor`, keep networking in `nonisolated`/actor services, don't silence warnings with `@unchecked Sendable`.
- **iPad supported by accident.** Universal target means iPad screenshots and iPad layout review. Fix: decide deliberately in intake; set `TARGETED_DEVICE_FAMILY`.
- **Fixed font sizes.** Breaks Dynamic Type. Fix: text styles and `@ScaledMetric` for spacing.
- **External payment links for digital content** without the relevant entitlement. Fix: follow 3.1.x for the storefront; when in doubt use IAP.

## Verify before done

Show the output of:

```bash
xcodebuild -version
xcodebuild test -scheme <App> -destination 'platform=iOS Simulator,name=iPhone 17'   # use a simulator that exists: xcrun simctl list devices
xcodebuild archive -scheme <App> -configuration Release -archivePath build/<App>.xcarchive
xcodebuild -exportArchive -archivePath build/<App>.xcarchive -exportOptionsPlist ExportOptions.plist -exportPath build/export
plutil -lint <App>/PrivacyInfo.xcprivacy
```

Then: TestFlight build processed without warnings in App Store Connect; run the main flow on a real device with VoiceOver on; screenshot at the largest accessibility text size; confirm the account deletion path; proofread against intake answers.

## Handover

- Repo with `AGENTS.md`, `MEMORY.md`, `CLAUDE.md`, README (build, test, release commands)
- TestFlight build number and version, release notes
- Privacy manifest + a table of data collected (feeds the App Store privacy label)
- Capabilities and entitlements list; APNs key ID location note (no key contents)
- Demo account for App Review (stored in the team vault, referenced by name)
- Release report as a bulleted list: what, where (TestFlight/App Store), version (build), what's left

## Examples

1. "Build an iPhone app in SwiftUI for logging gym workouts, with iCloud sync." → SwiftData + CloudKit app, charts, privacy manifest, TestFlight build.
2. "App Store Connect emailed ITMS-91053 about missing API declarations." → Finds the APIs, adds reason codes to `PrivacyInfo.xcprivacy`, updates SDKs, re-uploads cleanly.
3. "Add Google sign-in to my iOS app." → Adds Google sign-in plus Sign in with Apple (4.8), Keychain token storage, in-app account deletion.
4. "Make my app work on iPad." → `NavigationSplitView` layout, size-class adaptations, iPad screenshots list for publishing.

## References

- `references/swiftui-architecture.md`: state management, navigation, data, concurrency, accessibility patterns. Read when designing or reviewing code.
- `references/signing-and-submission.md`: certificates, profiles, API keys, archive/export, privacy manifest template, TestFlight. Read before the first upload.
- `references/sources.md`: official sources with URLs.
