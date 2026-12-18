# OWASP Top 10:2025 manual checklist (QA level)

Categories as published at top10.owasp.org (8th edition). Use on authorised targets only. Each check: Pass / Fail / Not tested (say why).

## A01:2025 Broken Access Control (now includes SSRF)
- [ ] As user A, change object IDs in URLs/API calls to user B's (IDOR); expect 403/404, not data
- [ ] Call admin/staff endpoints and pages as a normal user and logged out
- [ ] Change role/price/owner fields in request bodies (mass assignment)
- [ ] Use HTTP methods not offered in the UI (PUT/DELETE) on resources
- [ ] CORS: no `Access-Control-Allow-Origin: *` with credentials; no reflected arbitrary origins
- [ ] Features that fetch URLs (webhooks, image import, PDF render) reject internal addresses (SSRF)

## A02:2025 Security Misconfiguration
- [ ] Security headers present (see headers-checklist.md); directory listing off
- [ ] Default accounts/passwords removed; admin consoles not exposed publicly
- [ ] Debug mode off; verbose errors off in staging-as-prod config
- [ ] Cloud storage buckets not public unless intended

## A03:2025 Software Supply Chain Failures
- [ ] `npm audit` / `pip-audit` clean of unaccepted High/Critical
- [ ] Lockfiles committed; CI installs with `npm ci` / pinned versions
- [ ] Third-party scripts on pages are known and loaded from trusted origins (Subresource Integrity where practical)
- [ ] Build pipeline: protected branches, least-privilege CI tokens

## A04:2025 Cryptographic Failures
- [ ] HTTPS everywhere, HSTS set; no mixed content
- [ ] Sensitive data not in URLs, logs, or local storage
- [ ] Passwords stored with a slow hash (ask developers; check docs/config)

## A05:2025 Injection
- [ ] Inputs with `'`, `"`, `<script>`, `{{7*7}}`, `;` are rendered as text and don't break pages or queries (observe errors, don't exploit)
- [ ] Rich-text and markdown fields sanitised; file names escaped
- [ ] CSP limits inline script as defence in depth

## A06:2025 Insecure Design
- [ ] Business rules enforced server-side (price, quantity limits, coupon reuse, workflow order)
- [ ] Rate limits on sign-in, password reset, OTP, expensive endpoints
- [ ] Abuse cases discussed in the threat model

## A07:2025 Authentication Failures
- [ ] Lockout/throttling after repeated failures; no user enumeration in messages ("email or password incorrect")
- [ ] Session ID rotates at login; logout invalidates server session; idle timeout defined
- [ ] Password reset tokens single-use and expiring; MFA available for admins
- [ ] Cookies `Secure; HttpOnly; SameSite`

## A08:2025 Software or Data Integrity Failures
- [ ] Updates/plugins/packages verified (signatures, `npm audit signatures`)
- [ ] No unsafe deserialisation of client-provided data; webhooks verify signatures

## A09:2025 Security Logging & Alerting Failures
- [ ] Sign-in failures, access denials and admin actions are logged (ask to see a log entry from your test)
- [ ] Alerts exist for spikes in failures; logs contain no passwords/tokens

## A10:2025 Mishandling of Exceptional Conditions
- [ ] Malformed input, timeouts and dependency failures produce safe, generic errors (no stack traces)
- [ ] Failures fail closed (payment error doesn't mark order paid; auth service down doesn't grant access)
- [ ] Partial failures roll back (no half-created records)

## Deeper bar
OWASP ASVS 5.0.0 (May 2025): use Level 1 as a minimum for any app with users; Level 2 for apps handling sensitive data. Map requirements to tests for `expert` output.
