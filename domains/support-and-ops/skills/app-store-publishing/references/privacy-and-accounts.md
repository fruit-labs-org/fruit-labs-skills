# Privacy disclosures and account deletion

## Data inventory (fill once, use for both stores and the privacy policy)

| Source (feature or SDK) | Data type | Purpose | Linked to user? | Used for tracking? | Shared with third party? | Optional? | Retention |
|---|---|---|---|---|---|---|---|
| Sign-up | email, name | account management | yes | no | no | no | until deletion |
| Crash SDK | crash logs, device model | diagnostics | no | no | processor only | no | 90 days |
| Analytics SDK | app interactions, device ID | analytics | check SDK docs | check | check | consent? | per SDK |
| Ads SDK | advertising ID, coarse location | advertising | check | likely yes | yes | ATT / consent | per SDK |

How to fill it:
1. List every SDK from the lockfile / Podfile.lock / Gradle dependencies, not from memory.
2. For each, open the vendor's "data disclosure for App Store / Data safety" page and copy its declared collection.
3. Add your own backend collection (server logs, IP addresses, support tickets).
4. Map to Apple categories (Contact Info, Identifiers, Usage Data, Diagnostics, Location, ...) and Play categories (Personal info, App activity, Device or other IDs, ...).
5. Play distinguishes "collected" vs "shared"; transfers to a service provider acting for you are generally not "sharing" (read Play's definitions before answering).
6. Data encrypted in transit and deletion request availability are explicit Data safety questions.

## Account deletion spec (both stores)
- Entry point: Settings/Account → "Delete account", reachable in ≤ 3 taps, not hidden behind support chat.
- Flow: explain what is deleted and what is kept (e.g. invoices for tax law), re-authenticate, confirm, done screen.
- Subscriptions: tell users that deleting the account does not cancel an App Store / Play subscription; link to manage subscriptions.
- Backend: delete or anonymise personal data, including at processors (analytics, CRM, email tool), within a stated period.
- Play: a public **web page** to request deletion without the app (form or sign-in), naming the app/developer as on the listing; URL in Data safety.
- Sign in with Apple users: revoke the token via Apple's REST API on deletion.
- Log the deletion (without personal data) for audit.

This is a product and privacy checklist, not legal advice; for GDPR/CCPA/children's data obligations the client should get legal review.
