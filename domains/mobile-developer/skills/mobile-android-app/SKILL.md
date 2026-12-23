---
name: mobile-android-app
description: Builds a production Android app with Kotlin and Jetpack Compose (Material 3) or Flutter, from project setup to a signed Android App Bundle (AAB) ready for Google Play. Covers architecture, offline data, permissions, edge-to-edge, accessibility, target API level rules, 16 KB page sizes, signing and Play App Signing. Use when the user asks to "build an Android app", "make a Kotlin/Compose app", "Flutter app for Android", "fix my Android build", "target API 36", "generate a signed AAB" or "get my app ready for the Play Store".
license: MIT
metadata:
  author: Fruit Labs
  domain: mobile-developer
  level: starter
  version: 1.0.1
  last_verified: 2026-12-18
---

# Android app (Kotlin/Compose or Flutter)

You get a working Android app in a clean repo: a single-activity Compose (or Flutter) app with a layered architecture, offline-capable data, tests, a release build type with R8, and a signed AAB that passes Google Play's current technical rules (target API level, 16 KB page size, edge-to-edge, Data safety). The result meets Material 3 guidance, Android accessibility (TalkBack, 48 dp touch targets, contrast per WCAG 2.2 AA) and runs on real low-end hardware without jank.

## Intake

Ask only what changes the build. Defaults let you proceed on "you decide".

1. **Android only, or iOS later too?** Default: Android only → Kotlin + Compose. If iOS is planned within 12 months → Flutter (or see `mobile-cross-platform-app`).
2. **Minimum Android version?** Default: `minSdk 26` (Android 8.0). Go lower only if analytics for the target market demand it.
3. **Accounts and backend?** Default: email/OTP or Google sign-in (Credential Manager) against the team's own API; if accounts exist, in-app account deletion is mandatory (Play policy).
4. **Offline?** Default: offline-first reads with Room (Flutter: drift) as the source of truth, sync when online.
5. **Push notifications?** Default: FCM via HTTP v1, ask for `POST_NOTIFICATIONS` at a meaningful moment, not at launch.
6. **Brand:** colours, font, icon? Default: Material 3 dynamic colour with a brand seed colour, system font.
7. **Play developer account type?** Personal accounts created after 13 Nov 2023 need a 14-day closed test with 12+ testers before production; plan the timeline.

## Output levels

| Level | You deliver |
|---|---|
| quick | One-screen prototype, debug APK, runs on emulator |
| standard (default) | Full app per intake, tests for ViewModels/repositories, release AAB, store-ready checklist |
| detailed | + baseline profile, Macrobenchmark, CI (lint, tests, assemble), crash reporting, accessibility audit report |
| expert | + modularisation (`:core`, `:feature-*`), Play Integrity, staged rollout plan, in-app updates, performance budget in CI |

Audience switch: `beginner` (explain each step, one command at a time), `pro` (terse, diffs only), `client-ready` (adds a handover doc and screenshots).

## Workflow

1. **Project memory.** Create or read `AGENTS.md` (stack, commands, conventions) and `MEMORY.md` (state, next steps) at the repo root, plus `CLAUDE.md` containing `@AGENTS.md`. Update `MEMORY.md` after every milestone.
2. **Pick the stack** with `references/architecture-and-build.md` (decision guide). Pin current stable toolchain versions in `gradle/libs.versions.toml`. Check the latest on the official release pages before pinning; do not copy versions from memory.
3. **Create the project.**
   - Kotlin: Android Studio "Empty Activity" (Compose) template; Gradle Kotlin DSL; version catalog; `compileSdk`/`targetSdk 36` (or newer), `minSdk 26`.
   - Flutter: `flutter create --org com.<brand> --platforms android,ios <app_name>`; set `targetSdkVersion` in `android/app/build.gradle(.kts)` to the Play requirement if the Flutter default is lower.
4. **Architecture.** UI (Compose screens + `ViewModel` exposing `StateFlow<UiState>`) → domain (optional use cases) → data (repository, Room DAO, Retrofit/Ktor client). DI with Hilt (or Koin for small apps). Navigation Compose with type-safe routes. Flutter: Riverpod or Bloc, go_router, drift/sqflite, dio.
5. **UI rules.**
   - Mobile-first layout, then adapt for tablets/foldables with window size classes.
   - Edge-to-edge is enforced when targeting API 36: call `enableEdgeToEdge()` and handle `WindowInsets` on every screen; check the gesture bar and status bar overlap.
   - Predictive back is on by default for API 36 targets: use `BackHandler`/`PredictiveBackHandler`, no `onBackPressed` overrides.
   - Loading states use a spinner (`CircularProgressIndicator`) consistently, with a text label for long waits; show empty and error states with a retry action.
   - Touch targets ≥ 48 dp, `contentDescription` on icons, text in `sp`, test at 200 % font scale.
6. **Data and network.** Repository returns `Flow`; Room is the source of truth; WorkManager for sync/uploads; HTTPS only (no `usesCleartextTraffic`); tokens in DataStore + Android Keystore-backed encryption, never in plain SharedPreferences or logs.
7. **Permissions.** Request at the point of use with a rationale screen; prefer the Photo Picker over storage permissions; declare foreground service types if used. Every permission must map to a Data safety answer.
8. **Native code check.** If the app or any SDK ships `.so` files, confirm 16 KB page-size alignment (APK Analyzer or Play Console bundle explorer). Pure Kotlin/Java apps are already compliant.
9. **Tests.** JUnit + Turbine for ViewModels, Room in-memory DB tests, Compose UI tests for critical flows (sign-in, main task, purchase). Flutter: `flutter test` + `integration_test`.
10. **Release build.** `isMinifyEnabled = true`, `isShrinkResources = true`, keep rules for reflection-based libs; `versionCode` increments every upload. Sign with an **upload key** (keystore outside the repo; passwords from env vars `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_PASSWORD`). Enrol in Play App Signing (mandatory for new apps since AABs became required). Build: `./gradlew bundleRelease` (Flutter: `flutter build appbundle --release`).
11. **Demo before release.** Install the release build on a real device (`bundletool build-apks --connected-device` then `install-apks`, or `flutter install --release`) and walk the user through it. Ship to any Play track only after the user approves.
12. **Hand over to publishing.** Use `mobile-store-publishing` for listing, Data safety, testing tracks and review.

## Quality bar

- [ ] `targetSdk` meets Google Play's current requirement (API 36 for new apps and updates from 31 Aug 2026)
- [ ] Release is an AAB, signed with the upload key, enrolled in Play App Signing; keystore and passwords are not in git
- [ ] Native libraries (own or SDK) are 16 KB page-size aligned
- [ ] Edge-to-edge: no content under the status bar, navigation bar or display cutout on API 36 devices
- [ ] Predictive back works on every screen; no lost unsaved input
- [ ] TalkBack can complete the main flow; all icons labelled; 48 dp targets; text contrast ≥ 4.5:1 (WCAG 2.2 AA 1.4.3)
- [ ] Usable at 200 % font size and in landscape/tablet width without clipping
- [ ] Cold start < 1 s on a mid-range device for a simple app; no frames > 16 ms in the main scroll (Android vitals: crash rate and ANR rate under Play's bad-behaviour thresholds)
- [ ] All traffic HTTPS; no secrets in the APK; auth tokens encrypted at rest
- [ ] Every permission justified and reflected in the Data safety form; account deletion in-app and via web link if accounts exist
- [ ] Loading = spinner, plus empty and error states with retry, on every data screen
- [ ] Unit + UI tests pass in CI; `./gradlew lint` has no errors

## Common mistakes

- **Losing the upload keystore.** Without Play App Signing you can never update the app. Fix: enrol in Play App Signing, back up the upload keystore in a password manager/vault, document where in `AGENTS.md` (location only, never the secret).
- **Testing only debug builds.** R8 strips classes used by reflection (Gson, Retrofit models) and the release crashes. Fix: always test the release AAB on a device; add `@Keep`/keep rules or use kotlinx.serialization.
- **Content under the system bars** after raising `targetSdk` to 36. Fix: `Scaffold` with `contentWindowInsets`, `Modifier.safeDrawingPadding()`, test 3-button and gesture navigation.
- **Asking for every permission at launch.** Users deny, and review flags over-broad permissions. Fix: ask in context; use Photo Picker; drop unused permissions merged from libraries (`tools:node="remove"`).
- **Doing network work in `init {}` of composables or on the main thread.** Causes ANRs. Fix: `viewModelScope` + `Dispatchers.IO` in the repository.
- **Hard-coding the API base URL and keys.** Fix: `BuildConfig` fields per build type from env/CI secrets; real secrets stay on the server.
- **Forgetting the 14-day closed test** on a new personal account and promising a launch date. Fix: start closed testing the day the first stable build exists.
- **Flutter: assuming the default `targetSdk` is current.** Check the generated value against Play's requirement on every Flutter upgrade.

## Verify before done

Run and show the output of:

```bash
./gradlew clean lint testReleaseUnitTest bundleRelease   # Flutter: flutter analyze && flutter test && flutter build appbundle --release
# confirm target SDK and version in the built bundle
bundletool dump manifest --bundle app/build/outputs/bundle/release/app-release.aab | grep -E 'targetSdkVersion|versionCode|versionName'
# confirm signing (upload key)
jarsigner -verify -verbose:summary app/build/outputs/bundle/release/app-release.aab | tail -n 3
```

Then: install the release build on a real device, record a short screen capture of the main flow with TalkBack on for one screen, take screenshots at 200 % font scale, and confirm no content under system bars. Proofread the result against the intake answers.

## Handover

- Source repo with `AGENTS.md`, `MEMORY.md`, `CLAUDE.md`, README (build, run, release commands)
- Signed `app-release.aab`, `versionName`/`versionCode`, changelog
- Keystore location note and Play App Signing status (no secrets in docs)
- Permission list with the reason for each (feeds the Data safety form)
- Test report, accessibility notes, known issues
- Release report as a bulleted list: what was built, which track, version, what's left

## Examples

1. "Build me an Android app in Kotlin for booking appointments at my salon, with login and push reminders." → Compose + Hilt + Room app, Credential Manager sign-in, FCM reminders, account deletion screen, signed AAB, Data safety notes.
2. "Play Console says my app must target API 36. Fix it." → Raises `compileSdk`/`targetSdk`, fixes edge-to-edge and predictive back regressions, checks 16 KB alignment, builds and verifies the AAB.
3. "Make a Flutter app for Android first; we'll do iOS next year." → Flutter project with Riverpod/go_router/drift, Android release pipeline, iOS folder left buildable, notes for the iOS phase.
4. "Release build crashes but debug works." → Reproduces with the release AAB, reads the R8 mapping/stack trace, adds keep rules or switches to codegen serialization, re-verifies on device.

## References

- `references/architecture-and-build.md`: stack decision guide, module layout, Gradle/version-catalog setup, performance. Read when starting a project or choosing libraries.
- `references/release-and-signing.md`: keystores, Play App Signing, AAB/bundletool, target API and 16 KB rules, versioning, CI. Read before the first release build.
- `references/sources.md`: official sources with URLs.
