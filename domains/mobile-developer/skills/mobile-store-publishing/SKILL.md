---
name: mobile-store-publishing
description: Publishes and updates apps on Google Play and the Apple App Store - store listing copy, screenshots and graphics in the right sizes, Data safety form and App Store privacy nutrition label, age ratings, testing tracks and TestFlight, the 12-tester 14-day closed test for new personal Play accounts, account deletion rules, review submission, handling rejections and staged/phased rollouts. Use when the user says "publish my app", "submit to the App Store", "upload to Play Store", "app got rejected", "Guideline 5.1.1", "Data safety form", "store screenshots", "TestFlight", "closed testing", "production access" or "release an update".
license: MIT
metadata:
  author: Fruit Labs
  domain: mobile-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Play Store and App Store publishing

You get an app live (or an update shipped) on Google Play and/or the App Store with a complete, accurate listing: correctly sized screenshots and graphics, privacy disclosures that match the app's real data flows, an age rating, a tested build on the right track, and a review submission that anticipates the common rejection reasons. It follows Google Play Developer Program Policies and Apple's App Store Review Guidelines; it never tries to bypass or game review.

## Intake

1. **Which stores, new app or update?** Default: both stores, new app.
2. **Developer accounts:** organisation or personal, and when was the Play account created? Default: organisation (needs a D-U-N-S number; can take weeks). A personal Play account created after 13 Nov 2023 must run a closed test with ≥ 12 opted-in testers for 14 continuous days before applying for production.
3. **Data the app collects** (accounts, location, contacts, analytics, crash logs, ads SDKs)? Default: derive from the code, SDK list and permission list; confirm with the user.
4. **Release target:** date and markets/countries? Default: all countries where the content is legal; staged rollout on Play, phased release on iOS.
5. **Listing language(s)?** Default: English (en-US) first; add locales after launch.
6. **Monetisation:** free, IAP/subscriptions, ads? Default: free; if digital goods, IAP on both stores.

## Output levels

| Level | You deliver |
|---|---|
| quick | Checklist of what's missing for submission |
| standard (default) | Listing copy, screenshot set (sized and validated), privacy forms draft, age rating answers, build on test track, submission notes for reviewers |
| detailed | + localised listings for chosen markets, preview video plan, ASO keyword notes, rollout and rollback plan |
| expert | + custom store listings/product page optimisation experiments, release automation (fastlane/EAS Submit/Play Developer API), rejection-response playbook |

Audience switch: `beginner` (click-by-click in Play Console / App Store Connect), `pro` (checklists only), `client-ready` (listing doc for the client to approve).

## Workflow

1. **Project memory.** Record store app IDs, track status and dates in `MEMORY.md`; permanent facts (bundle ID/package name, account type, release process) in `AGENTS.md`.
2. **Pre-flight the build.** Android: AAB, `targetSdk` ≥ 36, signed with upload key, Play App Signing on. iOS: built with Xcode 26+ / iOS 26 SDK, privacy manifest, processed in App Store Connect without warnings. (See `mobile-android-app`, `mobile-ios-app`.)
3. **Policy self-check** (`references/review-rules.md`): account deletion (in-app on both; plus a web link on Play), login (Sign in with Apple when social login offered), payments (IAP for digital goods), permissions justified, no placeholder content, demo account ready, user-generated content has report/block/moderation.
4. **Listing copy.** Play: app name ≤ 30 chars, short description ≤ 80, full description ≤ 4000. Apple: name ≤ 30, subtitle ≤ 30, keywords ≤ 100 bytes (comma-separated, no spaces), promotional text ≤ 170, description ≤ 4000. No prices, rankings or "best" claims you can't support; no other brands' trademarks.
5. **Graphics** (`references/assets-and-sizes.md`). Apple: iPhone 6.9" set (1320×2868 portrait is one accepted size), iPad 13" set if iPad is supported (2064×2752); 1–10 per set. Play: icon 512×512 32-bit PNG ≤ 1024 KB; feature graphic 1024×500 JPEG/24-bit PNG no alpha; 2–8 phone screenshots per device type. Validate dimensions with the script:
   `python3 scripts/check_store_assets.py --store apple-iphone-6.9 path/to/screenshots/*.png`
   Screenshots show real app UI (frames and captions allowed), mobile-first, one message per shot, first two shots carry the value.
6. **Privacy disclosures.** Play Data safety form (data types collected/shared, purposes, encryption in transit, deletion request path + URL). Apple App Privacy (data types, linked to user, used for tracking) — must match `PrivacyInfo.xcprivacy` and every SDK. Privacy policy URL that loads over HTTPS on both.
7. **Ratings.** Play: IARC content rating questionnaire. Apple: updated age rating questionnaire (4+, 9+, 13+, 16+, 18+). Answer honestly; UGC and unrestricted web access raise the rating.
8. **Testing tracks.**
   - Play: internal testing (up to 100 testers, minutes) → closed testing (required 14-day/12-tester run for new personal accounts; recruit ~20 to absorb drop-outs) → apply for production access → production.
   - Apple: TestFlight internal → external (Beta App Review for the first build of a version).
   - Show the test build to the user and get approval before any production submission.
9. **Submit.** Apple: App Review Information with demo account, notes on non-obvious features, contact; choose manual release or phased release (7-day automatic ramp; can pause). Play: create production release, release notes, staged rollout percentage; send changes for review (managed publishing if you want to control go-live time).
10. **Handle the outcome.** Rejected → read the exact guideline cited, fix or reply in Resolution Center with specifics (where the feature is, screenshots/video). Appeal only with facts. Never resubmit unchanged hoping for a different reviewer.
11. **Post-launch.** Watch crash/ANR rates (Play Android vitals, Xcode Organizer), halt staged rollout if they rise, reply to reviews.
12. **Report** as a bulleted list (never a table): what was released, which store/track and URL, version (name + build/code), what's left (for example "iOS in review", "Play rollout at 20 %").

## Quality bar

- [ ] Build meets current technical minimums (Play API 36 target; Apple Xcode 26+/iOS 26 SDK)
- [ ] Account deletion: in-app on both stores; Play also has a working public web link entered in Data safety
- [ ] Data safety / App Privacy answers match actual collection including all SDKs (cross-checked against permissions and the privacy manifest)
- [ ] Privacy policy URL loads over HTTPS and names the app/developer
- [ ] Age/content rating questionnaires completed (Apple's new 13+/16+/18+ system)
- [ ] All screenshots pass `check_store_assets.py` for their target set; no alpha in Play feature graphic
- [ ] Listing text within limits; no unsupported claims, no third-party trademarks, no pricing in screenshots that will go stale
- [ ] Demo account + reviewer notes provided when login is needed
- [ ] Digital goods via IAP (Apple 3.1.1, Play Payments policy) unless an allowed exception applies
- [ ] New personal Play account: 12+ testers opted in for 14 continuous days before applying for production
- [ ] User approved the test build before production submission
- [ ] Staged rollout (Play) / phased release (Apple) configured for updates with risk

## Common mistakes

- **Data safety says "no data collected" while an analytics/crash SDK collects device IDs.** Leads to policy enforcement. Fix: list every SDK, read its data disclosure docs, answer for them too.
- **Account deletion only by emailing support.** Rejected under Apple 5.1.1(v) (outside highly regulated industries) and Play's User Data policy. Fix: in-app button that starts deletion, plus a web page for Play.
- **Wrong screenshot size, uploaded at the last minute.** Upload fails. Fix: generate at the exact accepted size from a device/simulator of that class and validate with the script first.
- **Testers drop out of the closed test** and the 14-day clock no longer qualifies. Fix: recruit more than 12, remind them to stay opted in, track daily.
- **Reviewer can't reach the feature** (geo-restricted, needs hardware, login broken). Fix: demo account, video link in notes, explain hardware/region.
- **Mentioning another platform in the iOS listing** ("also on Android") or using Android-style screenshots for iOS. Fix: platform-specific screenshots and copy.
- **Submitting a "beta" or placeholder build** to production review (Apple 2.1, 2.2). Fix: feature-complete builds only; use TestFlight/testing tracks for betas.
- **Forgetting to attach IAP products to the version** on first submission. Fix: add them under the version before submitting.

## Verify before done

Show:

```bash
python3 scripts/check_store_assets.py --store apple-iphone-6.9 store/ios/iphone/*.png
python3 scripts/check_store_assets.py --store apple-ipad-13 store/ios/ipad/*.png          # if iPad supported
python3 scripts/check_store_assets.py --store play-phone store/android/phone/*.png
python3 scripts/check_store_assets.py --store play-feature-graphic store/android/feature.png
python3 scripts/check_store_assets.py --store play-icon store/android/icon-512.png
curl -sI https://<domain>/privacy | head -n 1          # 200 over HTTPS
curl -sI https://<domain>/delete-account | head -n 1   # 200 over HTTPS (Play deletion link)
```

Then: screenshot each store's submission page showing all required sections complete (no warnings), the build's status (In review / Rolled out to X %), and proofread the listing against the intake.

## Handover

- `store/` folder: listing copy per store and locale (`listing.md`), screenshots and graphics by device set, release notes
- Privacy answers doc (Data safety + App Privacy) with the SDK inventory it was based on
- Age rating answers, demo account location (vault reference, not the password)
- Store URLs, app IDs, current track/rollout state
- Release report as a bulleted list: what, where, version, what's left

## Examples

1. "Publish my Flutter app to both stores; I have a personal Play account made last month." → Plan with the 14-day closed test, listing copy, validated screenshots, privacy forms, TestFlight + Play closed track, submission notes, timeline.
2. "Apple rejected us under 5.1.1(v)." → Adds in-app account deletion flow (with the backend endpoint), screenshots of the path, Resolution Center reply text, resubmission.
3. "Make the App Store and Play screenshots for my app." → Captures real screens at the correct device sizes, adds captions, validates with the script, organises in `store/`.
4. "Fill in the Data safety form for my app that uses Firebase Analytics, Crashlytics and Stripe." → SDK inventory, data types/purposes table, encryption/deletion answers, matching Apple App Privacy answers.

## References

- `references/assets-and-sizes.md`: exact asset sizes and limits per store, screenshot design tips.
- `references/review-rules.md`: the rules that cause most rejections on each store, with fixes and reply templates.
- `references/play-console-flow.md`: Play account types, tracks, production access, Data safety, staged rollout.
- `references/sources.md`: official sources with URLs.
- `scripts/check_store_assets.py`: stdlib-only PNG/JPEG dimension and format checker for store sets (`--list-stores` shows presets).
