---
name: mobile-2d-game
description: Builds and releases an original 2D mobile game for Android and iOS with compliant ads and in-app purchases. Covers engine choice (Godot, Unity, Defold), rewarded/interstitial ad placement, consent (Google UMP or another certified CMP for EEA/UK/CH, App Tracking Transparency on iOS), Google Play Billing and StoreKit 2 with server-side validation, loot-box odds disclosure, Families/Kids rules, target API level, Data safety and App Privacy labels, IARC age ratings. Use when the user asks for a mobile game, phone game, Android or iOS game, "add ads to my game", "add in-app purchases", or to get a game approved on Google Play or the App Store.
license: MIT
metadata:
  author: Fruit Labs
  domain: game-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# 2D mobile game (Android + iOS) with ads and in-app purchases

You get an original 2D game that runs at 60 fps on mid-range phones, monetises with ads and/or in-app purchases the way the stores allow, and passes Google Play and App Store review on the first or second try. Every store form (Data safety, App Privacy, age rating, ads declaration) is filled from a real inventory of the SDKs in the build. Legal and tax questions (consumer law, loot-box laws by country, VAT) are flagged for a professional, not answered.

**Original IP only.** Never clone an existing game, its name, icon, characters, art, audio, UI or level layouts (App Store guideline 4.1 rejects copycats; Play has an impersonation/IP policy too). Use only original or properly licensed assets and record each licence in `assets/LICENSES.md`.

## Intake

1. **Genre, session length, core loop?** Default: casual, 1–3 minute sessions, one core verb.
2. **Engine?** Default: Godot 4 (free, small builds, 2D-first). Unity 6 if the team knows it or needs its ads/IAP packages. Defold for very small 2D builds.
3. **Monetisation?** Default: rewarded ads + one "remove ads" non-consumable IAP. No loot boxes.
4. **Audience: are children (under 13 / under 16 in parts of the EEA) in the target audience?** Default: 13+ only, not "Designed for Families". If kids are included, the ads and analytics stack changes completely (see `references/store-policy.md`).
5. **Backend?** Default: none for single-player non-consumables; add a small server only for consumables, subscriptions or cross-device saves (needed for receipt validation).
6. **Regions?** Default: worldwide, which means EEA/UK/CH consent is required for personalised ads.

## Output levels

- **quick**: playable prototype APK/TestFlight build, no monetisation.
- **standard** (default): full game loop, rewarded + interstitial ads with consent, remove-ads IAP with restore, store listings, Data safety and App Privacy filled, internal/closed testing tracks.
- **detailed**: standard + consumable currency, server-side purchase validation, analytics funnel, remote config, A/B of ad frequency, localisation.
- **expert**: detailed + live-ops plan, subscription/battle pass, fraud handling (refund/voided purchase webhooks), crash-free ≥ 99.5% target with Crashlytics or similar.
- **Audience**: `beginner` explains store consoles step by step; `pro` gives checklists; `client-ready` adds a compliance sheet listing every SDK, data type and policy decision.

## Workflow

1. **Project setup**: portrait 1080×1920 logical (or 9:16 safe area), handle notches with safe-area insets; target 60 fps, allow 30 fps "battery saver".
2. **Platform minimums (Dec 2026)**:
   - Android: new apps and updates must target **API 36 (Android 16)** (deadline was 31 Aug 2026). Build an **AAB**; Play App Signing.
   - iOS: build with **Xcode 26 / iOS 26 SDK** (required for uploads since 28 Apr 2026); include a privacy manifest (`PrivacyInfo.xcprivacy`) and approved reasons for required-reason APIs, including those in third-party SDKs.
3. **Ads** (see `references/ads-and-consent.md`):
   - Consent first: certified IAB TCF CMP (Google UMP or other Google-certified CMP) for EEA/UK/CH before any ad request.
   - iOS: show ATT prompt (`ATTrackingManager.requestTrackingAuthorization`) only if you track; add `NSUserTrackingUsageDescription`. No prompt → no IDFA.
   - Rewarded: player-initiated button, clear reward, grant on the SDK's reward callback only.
   - Interstitial: only at natural breaks (level end), frequency cap (e.g. ≥ 60–90 s apart, never at first launch), never during play or right after a tap that wasn't meant for it.
4. **IAP** (see `references/iap.md`):
   - Android: Play Billing Library **8 or newer** (v7's extension ended 1 Nov 2026). Acknowledge purchases within 3 days or Google refunds them.
   - iOS: StoreKit 2; verify the signed JWS transaction (App Store Server Library on your server); listen to `Transaction.updates`; offer **Restore Purchases**.
   - Server: validate every consumable/subscription before granting; handle refunds/voids via Real-time Developer Notifications (Play) and App Store Server Notifications V2.
   - Random rewards for money (loot boxes, gacha) → show odds of each item type **before** purchase (Apple 3.1.1, Google Play policy). Some countries restrict paid loot boxes: get legal review.
5. **Saves**: local save + optional cloud (Play Games Services / iCloud key-value / own backend). Never store purchase entitlement only on device for consumables.
6. **Store forms**: build an SDK inventory (`docs/sdk-inventory.md`: SDK, version, data collected, purpose, shared?). Fill Play **Data safety**, **Ads** declaration, **Target audience and content**, IARC questionnaire; App Store **App Privacy**, age rating questionnaire, IAP products with review screenshots.
7. **Testing**: Play internal testing + license testers; StoreKit configuration file in Xcode for local IAP tests, then Sandbox/TestFlight. Note: new personal Play developer accounts must run a closed test with testers before production access (check the current requirement in Play Console).
8. **Release**: staged rollout (Play) / phased release (App Store); watch crashes and ANRs for 48 h before 100%.

## Quality bar

- [ ] Targets API 36+; AAB; Play Billing Library 8+ (Play Console shows no deprecation warning).
- [ ] Built with Xcode 26 SDK; privacy manifest present; ATT prompt only if tracking, with a usage string.
- [ ] No ad request before consent status is known in EEA/UK/CH; consent can be changed later from Settings (privacy options entry point).
- [ ] Ads never cover gameplay or controls; interstitials only at breaks and frequency-capped; rewarded ads always optional.
- [ ] All digital goods sold through store IAP (Apple 3.1.1; Play Payments policy), except where a store explicitly permits alternatives (e.g. US storefront link-outs on iOS) — documented if used.
- [ ] Restore Purchases works on a fresh install; consumables validated server-side; refunds revoke entitlements.
- [ ] Odds disclosed before purchase for any paid randomised item.
- [ ] If children are in the audience: Families policy (Play) / Kids Category rules (Apple 1.3): only Families self-certified ad SDKs, no third-party analytics/ads in Kids Category apps, no ATT tracking.
- [ ] Data safety and App Privacy answers match the SDK inventory, including third-party SDKs; account/data deletion path offered if accounts exist.
- [ ] Store metadata (icon, screenshots, previews, IAP icons) suitable for a 4+ audience (Apple 2.3.8).
- [ ] Accessibility: touch targets ≥ 44 pt (Apple HIG) / 48 dp (Material), no info by colour alone, separate music/SFX volume, haptics toggle (Game Accessibility Guidelines basic tier).
- [ ] Original IP; licences recorded; name/icon not confusable with another game.

## Common mistakes

- **Ads load before consent.** SDK initialised in `Awake/_ready` before the CMP returns. Fix: gate `MobileAds.initialize` and every load on consent status; test with UMP debug geography set to EEA.
- **Rewards granted on "ad closed" instead of "reward earned".** Players close early and still get rewards; or networks flag invalid traffic. Fix: grant only in the reward callback.
- **Purchases refunded after 3 days.** Play purchases never acknowledged. Fix: acknowledge (non-consumable) or consume (consumable) after granting.
- **"Remove ads" lost on reinstall.** No restore flow. Fix: query owned purchases at launch (Play) / `Transaction.currentEntitlements` (StoreKit 2) and offer a Restore button (Apple requires one for restorable purchases).
- **Data safety rejected.** Ad/analytics SDK data not declared. Fix: read each SDK's data disclosure page and declare collection *and* sharing.
- **Accidentally in Families.** Marking "ages 9–12" in target audience pulls the app into Families policy with stricter ads rules. Fix: choose the audience deliberately; if kids are included, switch ad stack before submission.
- **Interstitial on app open or after every level.** Low ratings and policy strikes ("disruptive ads"). Fix: cap frequency, skip the first sessions, never show on resume.
- **Upload rejected for old SDK.** Engine export template too old for API 36 / Xcode 26. Fix: update the engine before the deadline, not after.

## Verify before done

1. Fresh install on a real Android and a real iPhone; play a full session; force-quit mid-ad and mid-purchase; reinstall and Restore.
2. Consent: set UMP debug geography to EEA, reset consent, confirm no ad request before consent (check logs) and that the privacy options form opens from Settings.
3. IAP: Play license tester and StoreKit test file/Sandbox: buy, cancel, refund/void (Play test cards; Xcode transaction manager), confirm entitlement removal.
4. Performance: 10-minute session on a mid-range Android, 60 fps stable, no ANR, memory flat.
5. Compare Data safety / App Privacy answers line by line against `docs/sdk-inventory.md`.
6. Play pre-launch report clean; App Store Connect build processed with no warnings.

## Handover

- Source project, signed release builds (AAB, IPA via App Store Connect), keystore/upload-key location noted (never the key itself in the repo).
- `docs/sdk-inventory.md`, `docs/compliance.md` (consent, ATT, ads placement, IAP list, odds tables, age rating answers).
- Store listing assets: icon, screenshots per device size, feature graphic, short/long descriptions, privacy policy URL.
- `assets/LICENSES.md`; release notes; monitoring links (crash dashboard, Play Console vitals).

## Examples

1. "Make a simple 2D puzzle game for Android and iPhone with rewarded ads to get hints." → Godot 4 project, AdMob rewarded via consent-gated flow, ATT not requested (no tracking), store forms filled.
2. "Add a 'remove ads' purchase to my Unity game and make it work on both stores." → Unity IAP / Billing 8+ and StoreKit 2 flows, restore button, acknowledgement, test plan.
3. "My game was rejected by Google Play for Data safety, fix it." → SDK inventory, corrected Data safety answers, re-submission notes.
4. "Design a gacha for my mobile game that passes store review." → Odds table shown before purchase, pity rules documented, server-side validation, flag to check loot-box laws per country with a lawyer.

## References

- `references/ads-and-consent.md`: placement rules, UMP/CMP, ATT, SKAdNetwork/AdAttributionKit notes; read before step 3.
- `references/iap.md`: Billing 8+, StoreKit 2, server validation, refunds, loot-box odds; read before step 4.
- `references/store-policy.md`: target API, Xcode SDK, Families/Kids, Data safety, App Privacy, IARC; read before step 6.
- `references/sources.md`: all URLs used.
