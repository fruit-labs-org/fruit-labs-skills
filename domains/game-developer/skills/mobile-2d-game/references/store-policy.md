# Store policy checklist (as of 2026-12-18; re-check before each release)

## Google Play
- **Target API:** new apps and updates must target Android 16 (API 36) since 31 Aug 2026 (extension option to 1 Nov 2026). Apps below the requirement become unavailable to new users on newer Android versions.
- **Format:** Android App Bundle; Play App Signing; 64-bit native libraries.
- **Billing Library:** v8+ (see `iap.md`).
- **Data safety form:** required for every app on closed/open/production tracks (internal-only exempt), even apps that collect nothing (still need a privacy policy link). Declare data collected or shared by third-party SDKs. Ephemeral in-memory processing can be omitted; ad/profile use never counts as ephemeral. Answer the data-deletion question. Misrepresentation → update blocked or removal.
- **Target audience and content:** choosing ages under 13 brings the app under the Families policy.
- **Ads declaration:** "contains ads" must be accurate.
- **Content rating:** IARC questionnaire in Play Console; ratings apply across participating storefronts.
- **Randomised paid items:** disclose odds before purchase.
- **New personal developer accounts:** must complete a closed test with testers before production access (check current numbers in Play Console).

## Apple App Store
- **Build:** Xcode 26 + iOS 26 SDK for uploads since 28 Apr 2026. Apps must target iOS 13 or later from 9 Sep 2026 (per Apple's upcoming requirements page).
- **Privacy manifest** and approved reasons for required-reason APIs (including third-party SDKs) to upload.
- **App Privacy** labels in App Store Connect: declare data types, linked to user or not, used for tracking or not.
- **5.1.2(i):** tracking requires ATT permission.
- **3.1.1:** IAP for digital unlocks/currency; loot-box odds before purchase.
- **1.3 Kids Category:** no third-party analytics/ads (narrow contextual exception).
- **2.3.8:** icons, screenshots, previews and IAP icons must suit 4+.
- **4.1:** no copycats; no other developer's brand/icon/name.
- **Age rating questionnaire** in App Store Connect (Apple's own ratings system; it was revised in 2025 — answer the current questions, don't reuse old answers).
- **Restore Purchases** button for restorable products.

## Shared good practice
- Privacy policy URL live before submission, covering every SDK.
- Account deletion in-app if the game has accounts (both stores require a deletion path).
- Keep a `docs/compliance.md` with the date and answer of every form so updates stay consistent.
