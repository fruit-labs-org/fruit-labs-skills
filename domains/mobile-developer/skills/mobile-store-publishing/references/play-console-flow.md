# Google Play Console flow

## Accounts

- **Organisation:** needs a D-U-N-S number (can take up to ~30 days to obtain) and verification; no 12-tester rule.
- **Personal:** identity verification; if created after 13 Nov 2023, the closed testing requirement applies before production access.
- Developer verification and contact details are shown publicly; use a business address/email, not a personal one.

## Order of operations for a new app

1. Create app (name, default language, app/game, free/paid — free → paid is not possible later).
2. Dashboard "Set up your app": privacy policy, app access (demo login), ads declaration, content rating (IARC), target audience, news app, data safety, government app, financial features, health declarations as applicable.
3. Store listing: text, icon, feature graphic, screenshots, category, contact email/website.
4. Internal testing: upload AAB, add testers by email list, share opt-in link, verify install from Play.
5. Closed testing (personal accounts: ≥ 12 testers opted in for 14 continuous days). Collect feedback; publish fixes during the test (encouraged).
6. Apply for production access (personal accounts): answer questions about the test and readiness.
7. Production release: countries, release notes, staged rollout %. Send for review.
8. After approval: increase rollout gradually; monitor Android vitals; halt if crash or ANR rates climb.

## Data safety form tips

- Collected = leaves the device (to you or a third party). Shared = transferred to a third party (service providers acting on your behalf are generally excluded — read the definitions).
- Declare for every SDK: analytics, crash reporting, ads, auth, payments.
- Encryption in transit: yes only if all collection uses TLS.
- Deletion: describe the in-app path and paste the web URL.

## Release report (bulleted)

- What: <app> 1.4.0 — new booking flow, bug fixes
- Where: Google Play production, staged rollout 20 % — https://play.google.com/store/apps/details?id=<package>
- Version: 1.4.0 (10400), commit `<sha>`
- Left: raise rollout to 100 % after 48 h if vitals are stable; iOS build in review
