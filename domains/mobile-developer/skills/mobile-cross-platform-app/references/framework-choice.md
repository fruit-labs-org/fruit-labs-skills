# Framework choice

## Decision guide

| Signal | Flutter | React Native (Expo) | Native ×2 |
|---|---|---|---|
| Team skill | Dart is quick to learn | Team already writes React/TS | Separate Kotlin + Swift skills |
| Share code with a web app | Low | High (types, API client, validation, some UI logic) | Low |
| Custom, brand-heavy UI, animation | Strong (own renderer, Impeller) | Good (Reanimated, Skia) | Strongest per platform |
| Looks exactly like the platform | Needs adaptive widgets | Uses native components | Native |
| Heavy platform features (widgets, watch, car, background audio) | Platform channels per feature | Expo modules / native modules | Easiest |
| OTA fixes without store release | Not officially (Shorebird third-party) | Yes, EAS Update for JS/assets | No |
| Desktop/web from same code | Yes (varying maturity) | Web via React Native Web/Expo | No |

Rule of thumb: pick React Native + Expo when there is a React web product or team; Flutter when the UI is custom and there's no web code to share; native when the app lives on deep platform features or one platform dominates.

## Versions at time of writing (2026-12-18; check before pinning)

- Flutter 3.50 (11 Nov 2026), 3.50.1 patch; SwiftPM default for iOS/macOS since 3.44; CocoaPods trunk read-only from 2 Dec 2026 (existing pods still resolve).
- React Native 0.88 (Oct 2026). New Architecture only since 0.82; Hermes V1 default since 0.84.
- Expo SDK 58 (Oct 2026), targets iOS 27 era tooling. Check Expo's SDK/Xcode compatibility table before upgrading Xcode.
- Kotlin 2.5.0; Xcode 27 current, Xcode 26+ required for uploads.

## Library defaults

| Need | Flutter | Expo / RN |
|---|---|---|
| State | Riverpod | TanStack Query (server state) + Zustand (UI state) |
| Navigation | go_router | Expo Router |
| HTTP | dio | fetch/ky + generated client |
| Local DB | drift | expo-sqlite (+ Drizzle) |
| Secure storage | flutter_secure_storage | expo-secure-store |
| Push | firebase_messaging (+ flutter_local_notifications) | expo-notifications |
| Forms | reactive_forms / flutter_form_builder | react-hook-form + zod |
| E2E | Maestro, integration_test | Maestro, Detox |
| Crash | Crashlytics / Sentry | Sentry / Crashlytics |
| Builds | Codemagic, fastlane, GitHub Actions | EAS Build/Submit |

## Upgrade policy

- Upgrade one minor version at a time; read breaking changes; run E2E on both platforms.
- Expo: `npx expo install --fix` after SDK bumps; `npx expo-doctor`.
- Flutter: `flutter upgrade`, `flutter pub outdated`, `dart fix --apply`.
- After any upgrade, re-check Android `targetSdk` and iOS deployment target in generated native projects.
