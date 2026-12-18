---
name: mobile-cross-platform-app
description: Builds one app for Android and iOS with Flutter or React Native (Expo, New Architecture), plus the pieces clients usually also need - push notifications through FCM and APNs, a backend API and a web admin panel to manage users, content and notifications. Covers framework choice, project structure, offline data, deep links, OTA updates, CI builds (EAS / Codemagic / fastlane) and store-ready release builds. Use when the user asks for "an app for both Android and iPhone", "Flutter app", "React Native app", "Expo app", "push notifications", "an app with an admin panel/dashboard", or "convert my website into an app".
license: MIT
metadata:
  author: Fruit Labs
  domain: mobile-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Cross-platform app (Flutter or React Native) with push and admin panel

You get one codebase that ships a native-quality app to Google Play and the App Store, a backend API with auth, working push notifications on both platforms, and a secure web admin panel. Release builds meet each store's current technical rules (Play target API 36, App Store Xcode 26+/iOS 26 SDK, privacy manifests, account deletion), the UI meets WCAG 2.2 AA-equivalent mobile accessibility, and the admin panel follows OWASP ASVS basics.

## Intake

1. **Framework?** Default: Flutter if the team has no web/React code to share; React Native + Expo if the team writes TypeScript/React or shares logic with a web app. Decision guide in `references/framework-choice.md`.
2. **Main jobs of the app** (3–5 user stories)? Default: sign in, browse/list, detail, create/submit, notifications, profile with account deletion.
3. **Backend?** Default: own API (Node/TypeScript or Python) + PostgreSQL; Firebase/Supabase only for MVPs where the client accepts the lock-in.
4. **Push types?** Default: transactional (order status, reminders) + admin broadcast to segments; no marketing push without opt-in.
5. **Admin panel scope?** Default: users (view, disable, delete), content CRUD, send push to all/segment, basic stats; roles `admin` and `editor`.
6. **Hosting?** Default: API + admin on a container host (for example Coolify) with the database as a separate standalone resource, HTTPS on every domain (`api.<domain>`, `admin.<domain>`).
7. **Store accounts ready?** Default assumption: organisation accounts. A new personal Play account adds a 14-day, 12-tester closed test before production.

## Output levels

| Level | You deliver |
|---|---|
| quick | Clickable prototype on both simulators/emulators, mock data |
| standard (default) | App + API + admin panel + push, tests on core logic, release builds for both stores, deployment on HTTPS |
| detailed | + E2E tests (Maestro), CI building both platforms, crash reporting, analytics with consent, accessibility audit |
| expert | + OTA update channel strategy, feature flags, offline sync with conflict rules, load test of the push fan-out, runbooks |

Audience switch: `beginner`, `pro`, `client-ready` (handover doc, admin user guide, screenshots).

## Workflow

1. **Project memory.** Monorepo with `AGENTS.md`, `MEMORY.md`, `CLAUDE.md` (`@AGENTS.md`) at the root: `apps/mobile`, `apps/admin`, `services/api`. Update `MEMORY.md` after each milestone.
2. **Create the app.**
   - Flutter (3.50 stable at time of writing): `flutter create --org com.<brand> --platforms android,ios apps/mobile`. Riverpod, go_router, dio, drift. SwiftPM is the default iOS dependency manager since Flutter 3.44; CocoaPods trunk went read-only on 2 Dec 2026, so prefer plugins with SwiftPM support.
   - React Native via Expo (SDK 58, RN 0.88 at time of writing): `npx create-expo-app@latest apps/mobile`. New Architecture is the only architecture since RN 0.82; pick libraries that support it. Expo Router, TanStack Query, `expo-secure-store`, `expo-sqlite`, `expo-notifications`.
3. **Shared conventions.** Typed API client generated from the OpenAPI spec of `services/api` (`openapi-typescript` or `openapi-generator` for Dart). Environment per build profile (dev/staging/prod) with API base URL; no secrets in the app.
4. **UI rules.** Mobile-first, platform-appropriate navigation (bottom tabs, back behaviour), safe areas and Android edge-to-edge, 48 dp / 44 pt targets, labels for screen readers, Dynamic Type/font scale to 200 %. Loading states are spinners everywhere (`CircularProgressIndicator.adaptive()` / `ActivityIndicator`), plus empty and error states with retry.
5. **Auth.** Short-lived access token + refresh token from the API; store in Keychain/Keystore (`flutter_secure_storage` / `expo-secure-store`). Sign in with Apple required on iOS if Google/Facebook login is offered (Guideline 4.8). In-app "Delete account" calling an API endpoint that deletes or anonymises data (both stores require it) plus a public web page for deletion requests (Play).
6. **Push notifications** (full guide: `references/push-notifications.md`).
   - Android: FCM. iOS: APNs (directly, or via FCM which forwards to APNs using your `.p8` key).
   - Expo: `expo-notifications` + Expo push service, or FCM/APNs directly via `getDevicePushTokenAsync`.
   - Server sends with FCM HTTP v1 (OAuth2 service account; the legacy server-key API is shut down). Store tokens per device in a `device_tokens` table; delete tokens on `UNREGISTERED`/`410` responses.
   - Ask permission after the user understands the value; Android 13+ needs `POST_NOTIFICATIONS`.
7. **Backend and admin panel** (`references/admin-panel-backend.md`). API with role-based auth; admin is a separate web app (Next.js or a framework like Refine/React-Admin) behind admin-only login with MFA. Database is a standalone managed resource (not bundled inside the app's docker compose), with automated backups. Every domain gets SSL.
8. **Deep links.** Android App Links (`assetlinks.json`) and iOS Universal Links (`apple-app-site-association`) served over HTTPS from the web domain.
9. **Tests.** Unit tests for state/logic; widget/component tests for key screens; Maestro flows for sign-in → main task → sign-out on both platforms.
10. **Builds.** Expo: `eas build --platform all --profile production`. Flutter: `flutter build appbundle` and `flutter build ipa`. CI: EAS, Codemagic, GitHub Actions + fastlane. OTA updates (EAS Update) only for JS/asset changes; native changes need a store release. Never use OTA to change the app's purpose (store rules).
11. **Demo before release.** Show the app on real devices (internal track / TestFlight / dev build) and the admin panel on localhost or staging. Deploy API/admin to production and submit to stores only after user approval.
12. **Publish** with `mobile-store-publishing`. Report releases and deploys as bulleted lists (what, where/URL, version, what's left).

## Quality bar

- [ ] Android release targets API 36+, AAB signed, Play App Signing on
- [ ] iOS build from Xcode 26+ / iOS 26 SDK; privacy manifest includes all native SDKs' required-reason APIs
- [ ] Push works on a physical Android and iPhone in foreground, background and killed states; tap opens the right screen
- [ ] Invalid push tokens are pruned; broadcast to N devices doesn't block the API request (queued job)
- [ ] In-app account deletion + public deletion web page; Sign in with Apple where 4.8 applies
- [ ] Screen reader completes the main flow on both platforms; contrast ≥ 4.5:1; font scaling to 200 % works
- [ ] API and admin served over HTTPS only (valid certificate, HSTS); admin requires MFA and role checks server-side (OWASP ASVS V4 access control)
- [ ] Database runs as a standalone resource with daily backups and a tested restore
- [ ] No secrets in the app bundle; server keys only in server env vars (`FCM_SERVICE_ACCOUNT_JSON`, `APNS_KEY_ID`, `DATABASE_URL`)
- [ ] Spinner + empty + error states on every data screen in app and admin
- [ ] Crash-free sessions tracked; no crash in the reviewer's path

## Common mistakes

- **Choosing a library without New Architecture support** (RN). Build fails or the lib silently misbehaves. Fix: check reactnative.directory "New Architecture" flag before adding.
- **Push works in debug, not in TestFlight/production.** Debug builds use the APNs sandbox; release uses production. Fix: token-based `.p8` key (works for both), set `aps-environment` correctly, test on a TestFlight build.
- **Sending push synchronously** from the admin "Send" button to thousands of tokens. Request times out. Fix: enqueue a job, batch sends, report results back to the admin UI.
- **Admin panel on the same public API without role checks** ("hidden" routes). Fix: server-side authorisation on every admin endpoint; separate subdomain; MFA; audit log.
- **Bundling Postgres inside the app's compose stack.** Redeploys risk the data volume and backups are ad hoc. Fix: run the database as its own standalone resource with backups, connect via `DATABASE_URL`.
- **Using OTA updates for native changes** (new permission, new native module). App crashes. Fix: bump the runtime version; ship through the store.
- **WebView wrapper of a website.** Rejected under App Store 4.2 (minimum functionality) when it adds nothing. Fix: native navigation, offline cache, push, device features.
- **Forgetting the Play 14-day closed test** on personal accounts. Fix: start closed testing as soon as a stable build exists.

## Verify before done

Show:

```bash
# Flutter
flutter analyze && flutter test && flutter build appbundle --release && flutter build ipa --release
# Expo
npx expo-doctor && npx tsc --noEmit && npm test && eas build --platform all --profile production --non-interactive
# API
npm test   # or pytest; include an integration test for /push/send that mocks FCM
curl -sI https://api.<domain>/health | head -n 1     # expect HTTP/2 200 over valid TLS
```

Then: send a real test push from the admin panel to one Android and one iPhone (foreground/background/killed) and screenshot the results; run the Maestro flow on both platforms; restore the latest DB backup into a scratch database; proofread against the intake.

## Handover

- Monorepo with `AGENTS.md`, `MEMORY.md`, `CLAUDE.md`, READMEs per app
- Store-ready builds (AAB, IPA/TestFlight) with versions
- API and admin URLs (HTTPS), admin user guide, list of env var names (no values)
- Push setup notes: Firebase project ID, APNs key ID location, token cleanup job
- Database backup schedule and restore steps
- Deploy/release report as a bulleted list: what, where, version/commit, what's left

## Examples

1. "Build a Flutter app for my bakery's customers to order ahead, with an admin panel for staff and push when an order is ready." → Flutter app, Node API + Postgres, Next.js admin, FCM/APNs push on status change, store builds.
2. "Convert our React web app into iOS and Android apps." → Expo app sharing TypeScript types and API client with the web app, native navigation, push, offline cache (not a WebView wrapper).
3. "Push notifications don't arrive on iPhone in production." → Checks APNs environment, `.p8` key and bundle ID in Firebase, entitlements, token registration, tests on TestFlight.
4. "Add an admin dashboard to send announcements to all app users." → Admin page with role checks, segment picker, queued send job, delivery stats, audit log.

## References

- `references/framework-choice.md`: Flutter vs React Native vs native decision guide, versions, library defaults. Read first.
- `references/push-notifications.md`: FCM HTTP v1, APNs, Expo push, token lifecycle, payload examples.
- `references/admin-panel-backend.md`: API, admin panel, roles, hosting with standalone DB, SSL, backups.
- `references/sources.md`: official sources with URLs.
