# ASVS 5.0 Level 1 baseline for small internal tools

OWASP ASVS 5.0.0 was released 2025-05-30. Its chapters:
- V1 Encoding and Sanitization
- V2 Validation and Business Logic
- V3 Web Frontend Security
- V4 API and Web Service
- V5 File Handling
- V6 Authentication
- V7 Session Management
- V8 Authorization
- V9 Self-contained Tokens
- V10 OAuth and OIDC
- V11 Cryptography
- V12 Secure Communication
- V13 Configuration
- V14 Data Protection
- V15 Secure Coding and Architecture
- V16 Security Logging and Error Handling
- V17 WebRTC

This checklist is a practitioner's summary mapped to chapters. Use the official requirement IDs from the ASVS document when a client needs formal evidence.

| Area (ASVS chapter) | Check | Pass? |
|---|---|---|
| V1/V2 | Server-side validation of every field (type, length, range, enum). Parameterised SQL only. Output encoding by the template engine | |
| V2 | Business rules enforced server-side and in the DB (overlaps, stock, totals). Limits on bulk actions | |
| V3 | CSP, `X-Content-Type-Options: nosniff`, `frame-ancestors`/X-Frame-Options, `Referrer-Policy`. No inline secrets in JS | |
| V4 | API requires auth. Correct methods. CORS restricted to known origins. Rate limiting on auth and expensive endpoints | |
| V5 | Uploads: size limit, type allow-list by content, stored outside web root or in object storage, served with safe content-type, no execution | |
| V6 | Vetted auth library or IdP. MFA offered (required for owners). Login throttling. Secure reset flow. No default accounts | |
| V7 | Secure/HttpOnly/SameSite cookies. Session rotated on login and privilege change. Idle and absolute timeouts. Logout invalidates server-side | |
| V8 | Deny by default. Role + ownership + tenant checked on every request. IDOR tests per role | |
| V11 | No custom crypto. Platform-provided password hashing. Random IDs/tokens from a CSPRNG | |
| V12 | HTTPS everywhere, HSTS, TLS 1.2+ | |
| V13 | Secrets in env vars or a secret manager, not in the repo or images. Debug off in production. Dependencies patched, with an audit tool in CI | |
| V14 | Personal data minimised. Retention defined. Exports permission-checked and logged. Backups encrypted | |
| V16 | Security events logged (login success/fail, role changes, exports, admin actions) without secrets or full PII. Errors show no stack traces to users | |

Extra for internal tools:
- Off-boarding: deactivate the user (don't delete) and revoke sessions. List users quarterly.
- CSV formula injection: neutralise cells starting with `=`, `+`, `-` or `@` on export (OWASP CSV Injection guidance).
- Admin actions such as role changes and bulk delete need confirmation and an audit entry.
