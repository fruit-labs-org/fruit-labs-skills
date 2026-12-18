# Store requirements with dates (status on 2026-12-18)

Re-check both pages before every release: https://developer.apple.com/news/upcoming-requirements/ and https://developer.android.com/google/play/requirements/target-sdk

## Apple App Store Connect
| Since | Requirement | Verified |
|---|---|---|
| 9 Sep 2026 | iOS/iPadOS apps uploaded must target (minimum deployment) iOS 13 or later | yes |
| 28 Apr 2026 | Built with Xcode 26+ using the iOS/iPadOS/tvOS/visionOS/watchOS 26 SDK | yes |
| 31 Jan 2026 | Answer the updated age-rating questions (new age-rating system) to keep submitting updates | yes |
| 17 Feb 2025 | EU: apps without verified DSA trader status removed from the EU storefront | yes |
| 24 Jan 2025 | SHA-1 receipt intermediate expired: on-device receipt validation must support SHA-256 or use AppTransaction/Transaction APIs | yes |
| 1 May 2024 | Approved reasons for required-reason APIs (privacy manifest), incl. third-party SDKs | yes |
| ongoing | Account deletion in-app if account creation exists (Guideline 5.1.1(v)) | yes |

Pattern: Apple raises the Xcode/SDK floor each spring (around late April) to the SDK released the previous September. Expect a similar step in 2027 (not announced on the page at time of writing; check).

## Google Play
| Since | Requirement | Verified |
|---|---|---|
| 31 Aug 2026 | New apps and updates must target Android 16 (API 36); Wear OS and Android Automotive OS API 35; Android TV and Android XR API 34. Extension to 1 Nov 2026 was available on request | yes |
| 31 Aug 2026 | Existing apps must target ≥ API 35 to remain available to new users on newer Android versions | yes |
| 13 Nov 2023 (account creation date) | New personal accounts: closed test with ≥ 12 testers opted in continuously for ≥ 14 days before production access | yes |
| ongoing | Organisation accounts: valid D-U-N-S; payments profile legal name/address exactly match D&B; website and phone required; D-U-N-S can take up to 30 days | yes |
| ongoing | Play App Signing is the default for new apps (Google-generated key); upload key resettable, self-managed app signing key is not | yes |
| Aug 2021 | New apps must be published as Android App Bundles (AAB) | recalled, not re-opened this session |
| ongoing | Account deletion: in-app path + web link resource; declare in Data safety | yes |

Pattern: Play raises the target API each 31 August to the Android version released the previous year.

## Version numbers
- iOS: `CFBundleShortVersionString` (marketing, e.g. 2.3.0) + `CFBundleVersion` (build, must increase per upload of the same version).
- Android: `versionName` (display) + `versionCode` (integer, must increase every upload, across all tracks).
