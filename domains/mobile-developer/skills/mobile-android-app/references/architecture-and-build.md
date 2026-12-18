# Android architecture and build

## Stack decision guide

| Situation | Choose | Why |
|---|---|---|
| Android only, heavy platform APIs (widgets, Wear, Auto, background work) | Kotlin + Jetpack Compose | First-class APIs, best tooling, no bridge |
| Android + iOS with one team, mostly custom UI | Flutter | One codebase, pixel-consistent UI |
| Android + iOS, team knows React/TypeScript, shares code with a web app | React Native (Expo) | See `mobile-cross-platform-app` |
| Android + iOS but must feel fully native on each, logic shared | Kotlin Multiplatform (shared logic) + Compose/SwiftUI | Shares data/domain, keeps native UI |
| Existing Views/XML app | Keep Views, add Compose screen by screen via `ComposeView` | Big-bang rewrites stall |

## Versions (check before pinning; state as of 2026-12-18)

- Kotlin 2.5.0 (Dec 2026); K2 compiler; Compose compiler is the Kotlin Gradle plugin `org.jetbrains.kotlin.plugin.compose`, same version as Kotlin.
- Android Gradle Plugin 9.5.x (Oct 2026), needs Gradle 9.6+; supports up to API 37.
- Compose: use the Compose BOM (`androidx.compose:compose-bom`); the docs example shows 2026.08.00 — check the BOM mapping page for the newest.
- Android 17 (API 37) is stable since June 2026. Play's minimum is still API 36 for new apps/updates (from 31 Aug 2026). Targeting 37 is allowed and future-proof; test its large-screen resizability changes first.
- Flutter 3.50 (Nov 2026), Dart 3.x bundled.

## Module layout

Small app (< 15 screens): one `:app` module, packages `ui/<feature>`, `data`, `domain`, `di`.
Larger: `:app`, `:core:data`, `:core:database`, `:core:network`, `:core:designsystem`, `:feature:<name>`. Use convention plugins in `build-logic/` to keep Gradle files short.

## Layers

```
Screen (Composable, stateless) ← UiState
   ↑ events                     |
ViewModel (StateFlow<UiState>, viewModelScope)
   ↓
Repository (Flow<T>, offline-first)
   ↓                ↓
Room DAO        Retrofit/Ktor API
```

- One `UiState` data class per screen with `isLoading`, `items`, `error`. Render: loading → spinner; empty → message + action; error → message + Retry.
- Collect with `collectAsStateWithLifecycle()`.
- Navigation Compose type-safe routes (`@Serializable` route objects).
- Long-running/guaranteed work: WorkManager with constraints (network, charging).

## Library defaults

| Need | Kotlin | Flutter |
|---|---|---|
| DI | Hilt (Koin for tiny apps) | Riverpod |
| Network | Retrofit + OkHttp + kotlinx.serialization (or Ktor) | dio / http |
| DB | Room | drift |
| Images | Coil 3 | cached_network_image |
| Prefs | DataStore | shared_preferences + flutter_secure_storage for secrets |
| Auth | Credential Manager (passkeys, Google ID) | platform plugin / backend SDK |
| Push | Firebase Messaging (HTTP v1 server side) | firebase_messaging |
| Crash | Firebase Crashlytics or Sentry | same |

## Performance

- Baseline Profiles (`androidx.baselineprofile` plugin) typically cut cold start and first scroll jank; generate with Macrobenchmark on a physical device.
- Lazy lists: stable `key`s, `contentType`, avoid heavy work in composition; mark data classes `@Immutable` where appropriate.
- Images: request sized images from the server; never decode full-res photos into a 100 dp thumbnail.
- Measure with Android Studio profiler and `adb shell dumpsys gfxinfo <package>`; watch Play Console Android vitals (crash rate, ANR rate, excessive wake-ups).

## Accessibility (WCAG 2.2 AA mapped)

- Labels: `contentDescription` for icons; `null` for decorative images.
- Touch target ≥ 48×48 dp (Material) — exceeds WCAG 2.2 2.5.8 (24×24 CSS px).
- Contrast ≥ 4.5:1 text, 3:1 large text and UI components (1.4.3, 1.4.11).
- Font scale up to 200 % (1.4.4); Android 14+ non-linear scaling.
- Use `Modifier.semantics { heading() }` for headings; merge descendants for list rows.
- Test: TalkBack, Switch Access, Accessibility Scanner app, Compose UI tests with semantics matchers.

## Security (OWASP MASVS mapped)

- MASVS-STORAGE: no tokens in logs or plain prefs; use EncryptedFile/Keystore-backed keys.
- MASVS-NETWORK: HTTPS only; network security config without cleartext; consider pinning only if you can rotate pins.
- MASVS-CODE: R8 on; dependencies updated; no debuggable release.
- MASVS-RESILIENCE (high-risk apps): Play Integrity API verdicts checked on the server, never trusted on device.
