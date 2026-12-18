# Backend API and admin panel

## Shape

```
services/api     REST (OpenAPI) — Node/TypeScript (Fastify/NestJS) or Python (FastAPI)
apps/admin       Web admin — Next.js (App Router) or Refine/React-Admin on top of the API
PostgreSQL       standalone resource, backups on
Object storage   S3-compatible for uploads (signed URLs)
Worker/queue     push fan-out, emails, image processing (BullMQ+Redis or a DB-backed queue)
```

## API essentials

- Auth: email OTP/password + Sign in with Apple/Google verified server-side (validate ID token signature, audience, issuer). Access token 15 min, refresh token rotated and revocable.
- Endpoints the app always needs: `/auth/*`, `/me`, `DELETE /me` (account deletion), `/devices` (push token register/unregister), `/health`.
- Validation on every input (zod / pydantic); pagination; rate limits on auth endpoints.
- Versioning: keep old fields working for at least as long as old app versions are in use; add a `min_supported_version` endpoint to force-update very old clients gracefully.

## Admin panel

- Separate subdomain (`admin.<domain>`), its own login, MFA (TOTP/passkeys) required.
- Roles checked on the server for every request (`admin`, `editor`, `support`); UI hiding is not security.
- Screens: dashboard (counts, recent signups), users (search, view, disable, delete/anonymise, export on request), content CRUD with preview, push composer (title, body, deep link, segment, schedule, test-send to self), audit log.
- Loading uses spinners consistently; tables show empty and error states.
- Every destructive action has a confirmation dialog and lands in the audit log.

## Hosting (container platform such as Coolify)

- Deploy API and admin as apps from the repo; database (PostgreSQL) and Redis as **separate standalone resources**, not services inside the app's docker compose. Connect via `DATABASE_URL`, `REDIS_URL`.
- Every domain (`api.`, `admin.`, marketing site) gets an SSL certificate (Let's Encrypt), HTTP → HTTPS redirect, HSTS.
- Backups: daily DB backups to off-server S3-compatible storage, retention policy, monthly restore test.
- Env vars by name only in docs: `DATABASE_URL`, `JWT_SECRET`, `FCM_SERVICE_ACCOUNT_JSON`, `APNS_KEY_ID`, `S3_*`.
- Staging environment mirrors production; show changes on localhost/staging first, deploy to production only after approval.

## Security (OWASP ASVS 5.0 / OWASP Top 10 mapped)

- Access control enforced server-side and deny-by-default (Broken Access Control is #1 on OWASP Top 10).
- Passwords hashed with Argon2id/bcrypt; MFA for admins.
- Secrets never in git; dependency scanning in CI.
- CORS restricted to the admin origin; CSRF protection for cookie sessions; secure, HttpOnly, SameSite cookies.
- Logging without personal data; alert on repeated admin login failures.

## Deploy report template (bulleted, never a table)

- What: API v1.3.0 + admin panel (push composer added)
- Where: production — https://api.<domain>, https://admin.<domain>
- Version: commit `<sha>`, mobile build 1.3.0 (42)
- Left to do: App Store review pending; enable scheduled pushes next sprint
