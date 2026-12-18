# Android release and signing

## Google Play technical rules (verified 2026-12-18)

- **Target API level:** new apps and app updates must target Android 16 (API 36) or higher from 31 Aug 2026 (extension to 1 Nov 2026 was available on request). Existing apps must target API 35+ to stay visible to users on newer Android versions. Wear OS and Android XR have their own lower requirements. The rule is "within one year of the latest major Android release"; expect API 37 to become required in the 2027 cycle (not yet announced — check the policy page).
- **16 KB page sizes:** apps targeting Android 15+ must support 16 KB pages on 64-bit devices. Current Android docs say updates that don't support 16 KB can't be released from 1 Feb 2027 (an earlier blog said 1 Nov 2025; the docs date is newer). Pure Java/Kotlin apps are already fine; native code needs AGP 8.5.1+ / NDK r28+ style alignment and a rebuild.
- **App Bundle:** new apps publish as AAB; Play App Signing holds the app signing key.

## Keys

| Key | Who holds it | Lost? |
|---|---|---|
| App signing key | Google (Play App Signing) | Can't be lost by you |
| Upload key | You (keystore file) | Request an upload key reset in Play Console |

Create an upload keystore (store it outside the repo):

```bash
keytool -genkeypair -v -keystore /path/to/secure/upload-keystore.jks \
  -keyalg RSA -keysize 4096 -validity 10000 -alias upload
```

Gradle signing config reads env vars, never literals:

```kotlin
signingConfigs {
    create("release") {
        storeFile = file(System.getenv("ANDROID_KEYSTORE_PATH") ?: "missing.jks")
        storePassword = System.getenv("ANDROID_KEYSTORE_PASSWORD")
        keyAlias = System.getenv("ANDROID_KEY_ALIAS") ?: "upload"
        keyPassword = System.getenv("ANDROID_KEY_PASSWORD")
    }
}
```

Flutter: `android/key.properties` (git-ignored) referenced from `build.gradle(.kts)`, same env-var idea in CI.

## Versioning

- `versionCode`: integer, strictly increasing per upload across all tracks. A scheme like `yyMMddNN` or CI build number avoids collisions.
- `versionName`: human-readable semver (`1.4.0`). Flutter: `version: 1.4.0+42` in `pubspec.yaml` (name+code).

## Build and inspect

```bash
./gradlew bundleRelease
bundletool dump manifest --bundle app-release.aab | grep -E 'targetSdkVersion|versionCode'
bundletool build-apks --bundle app-release.aab --output app.apks --connected-device \
  --ks /path/to/secure/upload-keystore.jks --ks-key-alias upload --ks-pass env:ANDROID_KEYSTORE_PASSWORD
bundletool install-apks --apks app.apks
```

Check 16 KB: Android Studio → Build → Analyze APK → lib/ alignment warnings; or Play Console → App bundle explorer.

## CI outline (GitHub Actions or similar)

1. Checkout, set up JDK 17+ (match AGP requirement), cache Gradle.
2. `./gradlew lint testDebugUnitTest`.
3. On tag: decode keystore from a secret (`ANDROID_KEYSTORE_BASE64`) to a temp file, `bundleRelease`, upload artifact.
4. Optional: upload to internal track with the Play Developer API using a service account JSON in a secret. Promotion to production stays manual and needs user approval.

## Release gates

1. Release build installed on a real device and shown to the user.
2. User approves.
3. Upload to internal/closed track; check pre-launch report (crashes, accessibility, security warnings).
4. Staged rollout for production (for example 5 % → 20 % → 50 % → 100 %), halt if crash/ANR rate climbs.
5. Report as a bulleted list: what, which track, version (`versionName (versionCode)`), what's left.
