# Mobile developer cheatsheet (verified 2026-12-18)

## Working rules
- Every project root has `AGENTS.md` (permanent facts), `MEMORY.md` (state, next steps), `CLAUDE.md` = `@AGENTS.md`. Update MEMORY.md after each milestone.
- Design mobile-first; adapt to tablets/foldables second.
- Loading = spinner everywhere (`CircularProgressIndicator` / `ProgressView` / `ActivityIndicator`), plus empty and error states with Retry.
- Demo the release build on a real device (internal track / TestFlight) before any store submission. Submit or deploy only after the user approves.
- Release/deploy reports are bulleted lists: what, where (store/track/URL), version (name + build), what's left. Never a table.
- Backends: database as a standalone resource (not inside the app's compose), daily backups, SSL on every domain.

## Google Play
- New apps and updates must target **API 36** (Android 16) from 31 Aug 2026; existing apps API 35+ to stay visible on new Android.
- Publish **AAB**, sign with an **upload key**, use **Play App Signing**. Keystore never in git; passwords in env vars.
- **16 KB page sizes**: native libs must be aligned (updates blocked from 1 Feb 2027 per current docs). Pure Kotlin/Java is fine.
- API 36 targets: **edge-to-edge enforced**, **predictive back** on by default.
- New **personal** accounts (created after 13 Nov 2023): closed test, **≥ 12 testers, 14 continuous days**, then apply for production. Recruit ~20.
- **Account deletion**: in-app path **and** a public web link entered in Data safety.
- Data safety form must cover every SDK (analytics, crash, ads, payments).
- Assets: icon 512×512 PNG ≤ 1024 KB; feature graphic 1024×500 no alpha; 2–8 phone screenshots, sides 320–3840 px, ≤ 2:1.
- Use staged rollout; halt on crash/ANR spikes.

## Apple App Store
- Uploads need **Xcode 26+ / iOS 26 SDK** (since 28 Apr 2026); **iOS 27 SDK from April 2027**.
- **PrivacyInfo.xcprivacy** with every required-reason API (UserDefaults, file timestamps, boot time, disk space, keyboards) + reason codes; SDKs must ship their own.
- **5.1.1(v)**: account deletion must be startable in-app.
- **4.8**: social login → also offer Sign in with Apple (or equivalent).
- **3.1.1**: digital goods via IAP (StoreKit 2).
- **2.1**: no crashes/placeholders; give a demo account in App Review Information.
- Age ratings now 4+, 9+, 13+, 16+, 18+.
- Screenshots: iPhone 6.9" (1320×2868 / 1290×2796 / 1260×2736), iPad 13" (2064×2752 / 2048×2732) if iPad supported; 1–10 each.
- Tokens in Keychain; ATS on; 44×44 pt targets; Dynamic Type.

## Cross-platform
- Flutter 3.50; SwiftPM default for iOS; CocoaPods trunk read-only since 2 Dec 2026.
- React Native 0.88 + Expo SDK 58; **New Architecture only** since RN 0.82 — check library support.
- Push: FCM **HTTP v1** (OAuth2 service account; legacy API is shut down); APNs `.p8` token key; prune dead tokens.
- Android 13+: request `POST_NOTIFICATIONS` in context.
- OTA (EAS Update) for JS/assets only; native changes go through the stores.

## Accessibility and security
- WCAG 2.2 AA: 4.5:1 text contrast, labels on icon buttons, text scaling to 200 %, targets 48 dp / 44 pt.
- OWASP MASVS: no secrets in the app, HTTPS only, encrypted token storage, server-side checks for everything.

## Commands
```bash
./gradlew lint testReleaseUnitTest bundleRelease
bundletool dump manifest --bundle app-release.aab | grep targetSdkVersion
flutter analyze && flutter test && flutter build appbundle && flutter build ipa
npx expo-doctor && eas build --platform all --profile production
xcodebuild archive -scheme App -configuration Release -archivePath build/App.xcarchive
python3 scripts/check_store_assets.py --store play-phone store/android/phone/*.png
```
