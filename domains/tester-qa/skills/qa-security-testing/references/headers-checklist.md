# HTTP security headers and cookies checklist

Check with: `curl -sS -D - -o /dev/null https://staging.example.com/` (and one authenticated page, one API response).

| Header | Recommended (OWASP HTTP Headers Cheat Sheet) |
|---|---|
| Strict-Transport-Security | `max-age=63072000; includeSubDomains; preload` (add preload only when every subdomain is HTTPS) |
| Content-Security-Policy | Present and restrictive; no `unsafe-inline` for scripts if avoidable; `frame-ancestors` set |
| X-Frame-Options | `DENY` (or rely on CSP `frame-ancestors`, which supersedes it) |
| X-Content-Type-Options | `nosniff` |
| Referrer-Policy | `strict-origin-when-cross-origin` |
| Permissions-Policy | Disable unused features, e.g. `geolocation=(), camera=(), microphone=()` |
| Cross-Origin-Opener-Policy | `same-origin` (check it doesn't break OAuth pop-ups) |
| Cache-Control | `no-store` on sensitive responses |
| Content-Type | Correct type with `charset=UTF-8` for HTML |

Remove or neutralise: `Server` version details, `X-Powered-By`, `X-AspNet-Version`. Don't use: `Expect-CT`, `Public-Key-Pins`. `X-XSS-Protection`: don't set it (or set `0`); rely on CSP.

## Cookies
- Session cookies: `Secure; HttpOnly; SameSite=Lax` (or `Strict`); `__Host-` prefix where possible; no sensitive data in cookie values.

## TLS quick checks
- HTTP redirects to HTTPS (301/308); certificate valid and not expiring within 30 days; no mixed content in the browser console.
