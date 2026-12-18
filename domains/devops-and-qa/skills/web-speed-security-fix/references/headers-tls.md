# TLS, HSTS and security headers

## Certificates
- Use ACME (Let's Encrypt or another CA) with automatic renewal: certbot, acme.sh, Caddy, Traefik, or the CDN's managed certificates.
- **Lifetimes are shrinking:**
  - Let's Encrypt: 90 days → 64 days (Feb 2027) → 45 days (Feb 2028).
  - The CA/Browser Forum maximum drops to 47 days by March 2029.
  - Consequences: prefer clients that support **ARI** (ACME Renewal Information), never hard-code "renew every 60 days", and monitor expiry independently.
- **Dry-run the renewal:** `certbot renew --dry-run`, or your client's equivalent. Check the deploy hooks reload the web server.
- **Monitor expiry:** alert at 14 and 7 days left.
- **CAA:** `example.com. CAA 0 issue "letsencrypt.org"`. Add an `issuewild` record if wildcards come from another CA. Let's Encrypt checks the CAA record closest to the name and walks up the tree.
- **Mixed content:** find it with the DevTools console or a crawl. Fix the URLs at the source (database search-replace on staging first). `upgrade-insecure-requests` in CSP is a stopgap.

## HTTP → HTTPS
- Use one 301 hop on the **same host** first (`http://a.com` → `https://a.com`), then canonicalise (`https://a.com` → `https://www.a.com`). HSTS preload requires the same-host redirect.

## HSTS staging
| Stage | Header | Hold for |
|---|---|---|
| 1 | `max-age=300` | 1 day; check nothing breaks |
| 2 | `max-age=604800` | 1 week |
| 3 | `max-age=2592000` | 1 month |
| 4 | `max-age=63072000` | final (2 years) |
| +sub | add `includeSubDomains` | only after every subdomain (mail, legacy, staging, intranet names on the public domain) serves valid HTTPS |
| +preload | add `preload`, submit at hstspreload.org | needs max-age ≥ 31536000 + includeSubDomains + preload + valid certificate + same-host redirect; client sign-off, because removal is slow and not guaranteed everywhere |

## Security headers (OWASP HTTP Headers Cheat Sheet)
| Header | Value |
|---|---|
| Strict-Transport-Security | see staging above |
| X-Content-Type-Options | `nosniff` |
| Referrer-Policy | `strict-origin-when-cross-origin` |
| Permissions-Policy | `geolocation=(), camera=(), microphone=()`, plus anything else unused |
| X-Frame-Options | `DENY`, or CSP `frame-ancestors 'none'` (supersedes it) |
| Cross-Origin-Opener-Policy | `same-origin`. Test any OAuth/payment pop-ups. |
| Content-Security-Policy | start Report-Only; aim for nonce- or hash-based `script-src`, `object-src 'none'`, `base-uri 'none'`, `frame-ancestors` |
| X-XSS-Protection | don't set it (deprecated) |
| X-Powered-By | remove it |
| Server | remove the version, or use a generic value |

## Snippets
**nginx** (inside the `server { listen 443 ... }` block):
```nginx
add_header Strict-Transport-Security "max-age=300" always;   # stage 1
add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "geolocation=(), camera=(), microphone=()" always;
add_header X-Frame-Options "DENY" always;
server_tokens off;
```
- `add_header` in a nested `location` block **replaces** the inherited headers. Repeat them there or use an include file.

**Apache (.htaccess, mod_headers):**
```apache
Header always set Strict-Transport-Security "max-age=300"
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header unset X-Powered-By
```

**Cloudflare Workers static assets / Pages:** a `_headers` file in the output directory (`/*` then indented `Header: value` lines). Or use Transform Rules in the dashboard.

**PHP:** set `expose_php = Off` in php.ini to remove `X-Powered-By: PHP/x`.

## CSP rollout
1. Deploy `Content-Security-Policy-Report-Only` with a `report-to`/`report-uri` endpoint.
2. Collect reports for 1–2 weeks across the key flows, including checkout, login and embeds.
3. Replace inline scripts with nonces or hashes, and allow-list the needed origins.
4. Switch to enforcing. Keep reporting on.
