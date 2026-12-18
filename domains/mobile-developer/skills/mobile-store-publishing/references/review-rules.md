# Review rules that cause most rejections

Always read the current guideline text before quoting it to a reviewer. This is a checklist, not legal advice; for regulated apps (finance, health, gambling, kids) get professional review of the policy fit.

## Apple App Store Review Guidelines

| Guideline | What it means in practice | Fix |
|---|---|---|
| 2.1 App completeness | Crashes, broken links, placeholder text, missing demo account | Test Release build via TestFlight; provide demo account and notes |
| 2.3 Accurate metadata | Screenshots must show the app in use; no misleading claims; no other-platform references | Real UI screenshots, platform-specific copy |
| 3.1.1 In-app purchase | Digital content/features unlocked in-app must use IAP | StoreKit 2; restore purchases; follow storefront-specific link-out rules only where permitted |
| 4.2 Minimum functionality | Thin web wrappers rejected | Native navigation, offline, push, device features |
| 4.8 Login services | If a third-party/social login sets up the primary account, offer an equivalent privacy-focused option; Sign in with Apple satisfies it | Add Sign in with Apple |
| 5.1.1(i) Privacy policy | Link in App Store Connect and in the app | HTTPS privacy page |
| 5.1.1(v) Account deletion | Apps with account creation must let users initiate deletion in-app; support-only flows allowed only for highly regulated industries; explain billing for subscriptions | Settings → Delete account, confirm, delete server-side |
| 5.1.2 Data use | Tracking needs ATT permission | ATT prompt only if tracking; label accordingly |
| Age rating | Updated questionnaire (4+, 9+, 13+, 16+, 18+) | Answer in App Information |

Reply template (Resolution Center):

```
Hello App Review,
Thank you for the review. Regarding Guideline <x.y.z>: <feature> is available at <exact path, e.g. Profile → Settings → Delete account>.
We've attached a screen recording showing the full flow on build <version (build)>.
Demo account: provided in App Review Information.
```

## Google Play policies

| Policy | Practice | Fix |
|---|---|---|
| Target API level | New apps/updates target API 36+ (from 31 Aug 2026) | Raise targetSdk, fix behaviour changes |
| User Data – account deletion | In-app path + web link resource that loads, names the app/developer and makes deletion easy to find | Add both; enter URL in Data safety |
| Data safety | Declarations must be accurate and complete including SDKs | SDK inventory; update form with every release that changes data use |
| Permissions | Sensitive permissions (SMS, call log, all-files access, background location, exact alarm, etc.) need declarations and core-use justification | Remove or use alternatives (Photo Picker, approximate location) |
| Payments | Digital goods via Google Play Billing unless a program/region exception applies | Play Billing Library current version |
| Families | Apps targeting children follow Families policy and certified ad SDKs | Set target audience correctly |
| Testing requirement | New personal accounts: closed test ≥ 12 testers, 14 continuous days, then apply for production access | Recruit 15–25 testers, monitor opt-ins |
| Deceptive behaviour / metadata | No misleading claims, keyword stuffing, or impersonation | Honest copy |

Play rejection response: fix, then resubmit the release; for disputes use the appeal form in Policy status with specific evidence. Repeated violations can lead to account termination — don't experiment against policy.
