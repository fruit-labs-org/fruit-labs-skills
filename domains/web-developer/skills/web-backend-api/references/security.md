# API security

## ASVS 5.0 (released May 2025) — 17 chapters
V1 Encoding & Sanitization · V2 Validation & Business Logic · V3 Web Frontend Security · V4 API & Web Service · V5 File Handling · V6 Authentication · V7 Session Management · V8 Authorization · V9 Self-contained Tokens · V10 OAuth & OIDC · V11 Cryptography · V12 Secure Communication · V13 Configuration · V14 Data Protection · V15 Secure Coding & Architecture · V16 Security Logging & Error Handling · V17 WebRTC.
Levels: L1 (baseline, all apps), L2 (most apps with sensitive data), L3 (high value). Requirement IDs changed from 4.0.3 — map against the 5.0 text, not old checklists. (Chapter names from memory of the 5.0 release; confirm against the GitHub release.)

## Choosing auth
| Caller | Mechanism |
|---|---|
| Own browser app (same site) | Server session cookie: HttpOnly, Secure, SameSite=Lax; CSRF token or SameSite + Origin check for state-changing requests |
| Mobile app | OIDC Authorization Code + PKCE via the system browser; short access token + rotating refresh token in Keychain/Keystore |
| Third-party apps | OAuth 2.1-style: Auth Code + PKCE, scopes, consent |
| Server-to-server | API keys (random ≥ 32 bytes, prefix for identification, store hash, show once, rotate) or mTLS / client credentials |

## JWT rules (ASVS V9)
- Pin algorithm (`RS256`/`EdDSA`/`ES256`; HS256 only inside one service). Reject `none`.
- Verify `iss`, `aud`, `exp`, `nbf`; clock skew ≤ 60 s.
- Access tokens ≤ 15 min; revocation via short lifetime + refresh rotation with reuse detection.
- Keys via JWKS with `kid`; rotate.

## Passwords
- Use the auth library's hasher: Argon2id (OWASP baseline m=19 MiB, t=2, p=1) or bcrypt cost ≥ 10 (72-byte input limit).
- NIST SP 800-63B: length over complexity rules; check against breached lists; no forced periodic rotation.

## Headers (APIs that browsers call)
`Strict-Transport-Security: max-age=31536000; includeSubDomains` · `X-Content-Type-Options: nosniff` · `Content-Security-Policy: default-src 'none'; frame-ancestors 'none'` for JSON APIs · `Referrer-Policy: no-referrer` · `Cache-Control: no-store` on authenticated responses.

## CORS
- Explicit origin allow-list; `Access-Control-Allow-Credentials: true` only with exact origins; never reflect arbitrary `Origin`.

## SSRF (API7)
- Resolve DNS, reject RFC 1918 private ranges, loopback, link-local (169.254/16 incl. cloud metadata), IPv6 equivalents; re-check after redirects or disable redirects; allow-list schemes (https).

## Rate limiting (API4/API6)
- Per user and per IP, separate stricter buckets for login, OTP, password reset, signup. Return 429 + `Retry-After`. Store counters in Postgres/Redis, not memory, when running > 1 instance.

## Files (ASVS V5)
- Size limit, type by magic bytes, random server-side names, store outside web root / in object storage with private ACL, serve via signed URLs, scan if users share files.

## Logging (ASVS V16)
- Log auth events, authz failures, admin actions, input validation failures (sampled). Include request ID, user ID, IP. Exclude passwords, tokens, secrets, full PANs.

## Secrets
- Env vars or secret manager; `.env` git-ignored; rotate on staff change; different secrets per environment.
