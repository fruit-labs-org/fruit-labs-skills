---
name: app-store-publishing
description: Takes a finished iOS or Android app through Apple App Store Connect and Google Play Console - developer accounts (D-U-N-S for organisations), signing (Play App Signing, AAB), privacy nutrition labels and the Data safety form, account deletion, 2026 build requirements (Xcode 26 / iOS 26 SDK, Android 16 target API 36), Google Play's 12-tester 14-day closed test for new personal accounts, TestFlight, screenshots and metadata, review-rejection fixes and staged or phased rollout. Use when the user says "publish my app", "submit to the App Store", "upload to Google Play", "app got rejected", "Data safety form", "TestFlight", "closed testing 12 testers", or "release an update".
license: MIT
metadata:
  author: Fruit Labs
  domain: support-and-ops
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# App Store and Google Play publishing

You get an app live (or an update shipped) on the Apple App Store and Google Play with no avoidable rejections: accounts verified, builds signed and meeting the 2026 SDK floors, privacy disclosures that match what the code actually does, complete metadata and screenshots at the required sizes, testers run through TestFlight and Play testing tracks, and a staged rollout you can halt. The result follows the App Store Review Guidelines, the Google Play Developer Program Policies, and each store's current upload requirements. Rules are followed, never bypassed: no hidden features, fake reviews, review-time switches or misleading metadata.

Building the app itself is out of scope (see the mobile-developer skills, e.g. `mobile-store-publishing` for build-side setup); this skill is the release and store-operations side.

## Intake

| # | Question | Default if "you decide" |
|---|---|---|
| 1 | Which stores, and is this a first release or an update? | Both stores, first release |
| 2 | Individual or organisation account? Does the org have a D-U-N-S number? | Organisation (the business owns the app); apply for D-U-N-S now, it can take up to 30 days |
| 3 | If Google Play personal account: created after 13 Nov 2023? | Yes → plan the 12-tester / 14-day closed test before production |
| 4 | Does the app have accounts, payments/subscriptions, user-generated content, kids audience, health/finance data, location? | Accounts yes → in-app account deletion + web deletion link needed |
| 5 | Which third-party SDKs (analytics, ads, crash, auth)? | Inventory them: they drive privacy labels and Data safety answers |
| 6 | Release style? | Phased release (iOS) and staged rollout (Play) starting small, manual release after approval |

## Output levels

- **quick**: pre-submission checklist with pass/fail per store and the 3 biggest blockers.
- **standard** (default): accounts + signing checked, privacy forms drafted from the SDK inventory, metadata and screenshots specified, test tracks run, submission made, rollout plan.
- **detailed**: + rejection-proofing review against the guideline sections, reviewer notes with demo account, localisation plan, release notes, crash/ANR gates for rollout.
- **expert**: + release train (cadence, branching, version scheme), Fastlane/Gradle Play Publisher or App Store Connect API automation, policy-change watch list, appeal/resolution-centre playbook.
- Audience: `beginner` (click-paths in each console), `pro` (checklists + commands), `client-ready` (what the client must provide/sign, timeline with waiting periods).

## Workflow

1. **Accounts (start first: longest waits).**
   - Apple Developer Program: individual or organisation; organisations need a D-U-N-S number and legal entity name matching it. Enable 2FA. Add team members with least-privilege roles (App Manager, Developer, Marketing).
   - Google Play Console: organisation accounts need a D-U-N-S number whose legal name and address **exactly match** the payments profile, an organisation website and phone, and OTP-verified contact emails/phones. New **personal** accounts (created after 13 Nov 2023) must run a closed test with **at least 12 testers opted in for 14 consecutive days** before applying for production access.
   - EU distribution: declare DSA trader status (App Store requires it; Play shows trader info).
2. **Build requirements (2026)** - check `references/requirements-2026.md` each release:
   - Apple: since 28 Apr 2026 uploads must be built with **Xcode 26+** and the 26 SDKs; since 9 Sep 2026 iOS/iPadOS apps must have a **minimum deployment target of iOS 13+**. Privacy manifest with approved reasons for required-reason APIs (incl. third-party SDKs). Age-rating questionnaire answered under the new age-rating system.
   - Google Play: since 31 Aug 2026 new apps and updates must **target Android 16 (API 36)** (Wear OS/Automotive API 35; TV/XR API 34); extension to 1 Nov 2026 was available on request. Existing apps targeting ≤ API 34 stop being offered to new users on newer Android versions.
3. **Signing.**
   - Play: publish an **Android App Bundle (.aab)**; use **Play App Signing** (default for new apps). Keep the upload key in a password manager/HSM and back it up; it can be reset by Google if lost, the app signing key cannot if self-managed. `versionCode` must increase every upload.
   - Apple: automatic signing in Xcode or App Store Connect API keys in CI (`ASC_KEY_ID`, `ASC_ISSUER_ID`, key file path in env, never committed). Bump `CFBundleVersion` every upload.
4. **Privacy disclosures from facts, not guesses.** Build a data inventory per SDK and feature (what data, purpose, linked to identity, tracking, shared). Fill Apple's App Privacy (nutrition labels) and Play's Data safety form from that same table (`references/privacy-and-accounts.md`). Add a privacy policy URL that covers both. If tracking across apps/sites on iOS: App Tracking Transparency prompt.
5. **Account deletion.** If users can create an account: in-app path to delete the account and its data (Apple 5.1.1(v), Google Play), plus on Play a **web link** where users can request deletion without the app, declared in the Data safety section. Say what is retained and why, and how long deletion takes.
6. **Store listing.** Name, subtitle/short description, full description, keywords (Apple), category, support URL, privacy URL, contact email. Screenshots (`references/store-assets.md`): Apple ≥ 1 per required size, up to 10, no alpha (6.9" e.g. 1320×2868; 6.1" class 1206×2622; iPad 13" 2064×2752); Play phone 2–8, sides 320–3840 px, max ratio 2.3:1, icon 512×512 PNG ≤ 1 MB, feature graphic 1024×500. Show the real app; no device frames claiming features that don't exist.
7. **Testing tracks.** iOS: TestFlight internal testers first, then external (needs Beta App Review). Play: internal testing → closed testing (the 12×14 rule for new personal accounts) → production. Gate on crash-free sessions and ANR rate (Play Android vitals bad-behaviour thresholds).
8. **Reviewer readiness.** App Review notes: demo account with sample data (never a real customer's), steps to reach every gated feature, explanation of anything non-obvious (background location, VPN, health). Make sure the backend is live and not geo-blocked for reviewers.
9. **Submit and release.** Manual release after approval. iOS phased release over 7 days (pause if crash rate rises); Play staged rollout (e.g. 5 % → 20 % → 50 % → 100 %, halt if vitals regress). Respond to rejections in the Resolution Center / Play policy status with a fix, not an argument; appeal only when the reviewer is factually wrong, with evidence.
10. **After launch.** Monitor crash/ANR, reviews (reply politely, no incentives for ratings), and the requirement pages for next year's SDK floor.

## Quality bar

- [ ] Built with the current required toolchain: Xcode 26+ / iOS 26 SDK; Android `targetSdk` 36 (or the platform-specific level)
- [ ] App Review 2.1: no crashes, no placeholder content, demo account works, all URLs live
- [ ] 2.3 Accurate metadata: screenshots show the real app, no other platforms' names, no prices in screenshots that can change
- [ ] 4.2 Minimum functionality: more than a wrapped website
- [ ] 3.1.1: digital goods/subscriptions use in-app purchase where required (check current storefront rules)
- [ ] 4.8: if third-party login, the required privacy-focused login option is offered
- [ ] 5.1.1(v) / Play: in-app account deletion; Play web deletion link declared
- [ ] Privacy labels and Data safety match the SDK inventory and the privacy policy; privacy manifest present
- [ ] Play: AAB, Play App Signing, upload key backed up, `versionCode` incremented
- [ ] Permissions: each one used, justified in the prompt text, and declared (Play sensitive permissions forms where needed)
- [ ] Screenshots at required sizes and counts; icon/feature graphic within spec
- [ ] Rollout staged/phased with a named person watching crash/ANR for the first 72 h

## Common mistakes

- **Starting the D-U-N-S or org verification last.** Adds weeks. Fix: step 1, day 1; legal name and address identical everywhere.
- **New personal Play account plans a launch date without the closed test.** Production access is blocked until 12 testers × 14 consecutive days are done. Fix: recruit ~15–20 testers (some drop out), start the test early.
- **Data safety copied from a template.** An ads/analytics SDK collects device IDs that the form says aren't collected → policy strike. Fix: inventory SDKs, read each SDK's data-disclosure page, answer from that.
- **Account deletion only by emailing support.** Rejected on both stores. Fix: in-app flow + web link.
- **Demo account expired or 2FA-locked.** Instant 2.1 rejection. Fix: dedicated reviewer account without 2FA or with instructions, data seeded.
- **Losing a self-managed Android signing key.** App can't be updated. Fix: Play App Signing; upload key backed up in two places.
- **Lowering the deployment/min SDK in a panic** to fix a crash. Fix: crash fix in code; keep targets per requirements.
- **Releasing to 100 % at once.** A crash hits every user. Fix: phased/staged rollout with halt criteria.
- **Gaming review** (hidden switches, different behaviour for reviewers). Leads to removal and account termination. Never do it.

## Verify before done

1. Show the build settings: Xcode version + SDK (`xcodebuild -version`, `xcodebuild -showsdks`), deployment target; Android `targetSdk`/`compileSdk` from `build.gradle(.kts)` and `bundletool dump manifest --bundle app.aab | grep -E 'targetSdk|versionCode'`.
2. Store console screenshots or exported status: privacy labels and Data safety saved, no policy warnings, account deletion link set.
3. TestFlight/closed test evidence: tester count and days (Play), crash-free rate.
4. Screenshot dimensions checked (`sips -g pixelWidth -g pixelHeight *.png` on macOS or `file *.png`), counts per size within limits.
5. Submission status: "Waiting for Review"/"In review" (Apple), "In review"/"Changes approved" (Play), then rollout percentage set.
6. Re-read intake: every store, account type and feature (accounts, payments, kids) has its matching checklist item ticked.

## Handover

- Release checklist with each store's ticks, dates and screenshots
- Data inventory table (SDK → data → purpose) used for both privacy forms, plus privacy policy URL
- Reviewer notes and demo-account location (credentials stored in the owner's password manager, not the doc)
- Signing: which keys exist, where they are stored (by name), who can access, recovery steps
- Rollout plan and halt criteria; next requirement deadlines (Apple Xcode floor each spring, Play target API each 31 Aug)

## Examples

1. "Publish my Flutter app to both stores; it has logins and a subscription." → account checks, target API 36 / Xcode 26 build, IAP and Play Billing reminder, deletion flow, privacy forms from SDK list, TestFlight + closed test, phased rollout.
2. "Google says I need 12 testers for 14 days before production. Help me plan it." → closed-test plan: tester recruitment (≥ 15), opt-in link, daily engagement plan, calendar to production application.
3. "Apple rejected us under 5.1.1(v) and 2.1." → in-app deletion flow spec, working demo account, reviewer reply text.
4. "Ship our app update to 10 % of Android users first." → staged rollout at 10 %, vitals gates, halt/resume commands in Play Console.

## References

- `references/requirements-2026.md`: dated SDK/toolchain floors and account rules for both stores. Read before every release.
- `references/privacy-and-accounts.md`: data inventory template, privacy label / Data safety mapping, account deletion spec.
- `references/store-assets.md`: screenshot, icon and listing specs per store.
- `references/review-rejections.md`: common rejection reasons by guideline/policy and fixes.
- `references/sources.md`: official pages with what was verified.
