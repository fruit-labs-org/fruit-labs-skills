---
name: web-speed-security-fix
description: Audit and fix a live website's speed and security. It covers Core Web Vitals (LCP, INP, CLS) from field and lab data, SSL/TLS and HSTS, security headers, malware or hack cleanup with Google review, and tested backups. The output is a before/after report with proof. Use it when the user says "my site is slow", "improve PageSpeed score", "fix Core Web Vitals", "SSL error", "not secure warning", "add HSTS", "security headers", "site hacked", "malware", "Google says this site may be hacked", "set up backups", or "WordPress site cleanup".
license: MIT
metadata:
  author: Fruit Labs
  domain: devops-and-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Website speed and security fixes

You get a measured before/after on a live site. Core Web Vitals reach "good" at the 75th percentile (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1), TLS is valid and auto-renewing, HSTS and the security headers are set in stages, any infection is removed at its entry point and reviewed by Google, and backups are proven by a restore. Every claim is backed by a report, a header dump or a restore log.

## Intake

1. **What is the URL, and what is the stack and host?** For example WordPress on shared hosting, a static site on a CDN, or Node on a VPS. Default: detect it from headers, HTML and DNS (`curl -sI`, `dig`).
2. **Which problem is first: speed, security, hacked, or backups?** Default: if hacked, that comes first. Then TLS and headers, then speed, then backups.
3. **What access do you have?** Hosting panel, SSH/SFTP, DNS, CDN, CMS admin, Search Console. Default: ask for the least privilege that covers the fix. Never ask for passwords in chat. Use temporary accounts or tokens.
4. **Which pages matter most?** Default: home, the top landing page, and the main conversion page (checkout, contact).
5. **Are all subdomains HTTPS-only today?** Default: unknown. Don't use `includeSubDomains` or `preload` until it's verified.
6. **Is there a staging copy?** Default: create one, or at least take a full backup, before changing anything.

## Output levels

- **quick:** a PageSpeed Insights run plus a header and TLS check, with the top 3 fixes applied and re-measured.
- **standard (default):** CrUX field data plus a Lighthouse lab run on 3 templates. All CWV fixes within the stack. TLS, HSTS (staged) and core headers. Backups set up and a restore tested.
- **detailed:** standard, plus a WebPageTest filmstrip, a JS and third-party budget, CSP in report-only mode, a full malware scan, and monitoring for CWV and certificate expiry.
- **expert:** detailed, plus an enforced CSP, an HSTS preload decision, WAF and rate-limit rules, an incident write-up for hacks, and a quarterly runbook.
- **Audience:**
  - `beginner`: explain each metric
  - `pro`: a fix list with diffs
  - `client-ready`: a one-page before/after with screenshots

## Workflow

1. **Back up first.** Take files and the database. Store the backup off the server, record its checksum, and keep it numbered (`site-backup-001.tar.gz`). Don't continue without it.
2. **Baseline.** Save every result to `audit/<date>/`:
   - **Field data:** PageSpeed Insights or the CrUX API for the URL and the origin, at the 75th percentile, mobile and desktop.
   - **Lab data:** `npx lighthouse <url> --preset=desktop --output=json --output-path=audit/lh-desktop.json`, and a mobile run with the default settings. Run each 3× and take the median.
   - **Headers and TLS:** `scripts/check_headers.sh https://<host>`. Also check `openssl s_client -connect <host>:443 -servername <host> </dev/null 2>/dev/null | openssl x509 -noout -dates -issuer`.
3. **Hacked?** If so, follow `references/malware-cleanup.md` now:
   - isolate the site
   - preserve evidence
   - find the entry point
   - clean or restore from a known-good backup
   - rotate every credential
   - patch the hole
   - request a Google review
4. **TLS and HSTS:**
   - Use an ACME client with automatic renewal. Plan for shorter certificate lifetimes, because Let's Encrypt is moving to 64 days and then 45. Prefer ARI-capable clients and never hard-code a 60-day renewal.
   - Redirect HTTP to HTTPS on the same host (301).
   - Stage HSTS: `max-age=300`, then `604800`, then `2592000`, then `63072000`. Add `includeSubDomains` only after every subdomain serves HTTPS.
   - `preload` is close to permanent. It needs `max-age ≥ 31536000` plus `includeSubDomains` and `preload`, and it needs the client's explicit sign-off.
   - Add a CAA record (`0 issue "<ca-domain>"`) for the CA you actually use.
5. **Security headers** (OWASP cheat sheet values, details in `references/headers-tls.md`):
   - `X-Content-Type-Options: nosniff`
   - `Referrer-Policy: strict-origin-when-cross-origin`
   - `Permissions-Policy` that disables unused features
   - `X-Frame-Options: DENY` or CSP `frame-ancestors 'none'`
   - `Cross-Origin-Opener-Policy: same-origin`
   - Remove `X-Powered-By` and version banners in `Server`.
   - Ship CSP as `Content-Security-Policy-Report-Only` first, then enforce it once the reports are clean.
6. **Speed fixes in impact order** (`references/core-web-vitals.md`):
   - **LCP:**
     - Find the LCP element. It mustn't be lazy-loaded. Give it `fetchpriority="high"` and preload it if it's discovered late.
     - Serve it as AVIF/WebP at the right size.
     - TTFB under about 0.8 s: page cache, CDN, fix slow queries.
     - Remove render-blocking CSS and JS.
   - **INP:**
     - Break up long tasks over 50 ms and cut third-party scripts.
     - Defer non-critical JS, yield to the main thread, and avoid layout thrash in event handlers.
   - **CLS:**
     - Give images and embeds `width`/`height` or `aspect-ratio`.
     - Reserve space for ads and banners.
     - Use `font-display` with size-adjusted fallbacks, and don't inject content above existing content.
7. **Backups:**
   - Follow 3-2-1: 3 copies, 2 media, 1 off-site. At least one copy is immutable or versioned.
   - Schedule daily database and file backups. Encrypt them, set retention to at least 14 daily and 8 weekly, and alert on failure.
   - **Restore test:** restore to staging and load the 3 key pages. A backup that hasn't been restored doesn't count.
8. **Re-measure** with the same tools and settings, and fill in `references/report-template.md`. Field data (CrUX) lags by about 28 days, so report the lab improvement now and schedule a field re-check.
9. **Monitoring:** certificate expiry alerts, uptime checks, and a weekly CWV check (see `monitoring-incident-response`).

## Quality bar

- [ ] A backup was taken before the first change, and a restore was tested on staging.
- [ ] Field CWV at p75 (where data exists): LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, or the gap is documented with a plan.
- [ ] Mobile Lighthouse performance is improved and reported as the median of 3 runs, with the same settings before and after.
- [ ] TLS is valid, auto-renews, has no mixed content, and HTTP redirects to HTTPS with a 301 on the same host.
- [ ] HSTS is present with a staged max-age. `includeSubDomains` and `preload` are only used with verification and sign-off.
- [ ] The OWASP core headers are present, `X-Powered-By` is removed, and CSP is at least report-only.
- [ ] A CAA record matches the CA in use.
- [ ] If hacked: the entry point is identified and patched, credentials are rotated, a clean scan was run, and a Google review was requested and accepted.
- [ ] Backups are 3-2-1 with one off-site, versioned or immutable copy, encrypted, with failure alerts.
- [ ] The before/after report has evidence files.

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| Chasing a 100 Lighthouse score while field INP stays poor | Lab data has no real interactions | Prioritise CrUX field p75. Reproduce INP with the Performance panel on a throttled CPU. |
| Lazy-loading the hero image | Blanket lazy-load plugins | Exclude the LCP image, and add `fetchpriority="high"` to it. |
| Stacking 3 cache and optimiser plugins | Each one "fixes" the same thing | Use one page cache, one asset pipeline, and a CDN, and remove the rest. |
| HSTS `preload` on day one, while a subdomain is still HTTP-only | Copying a header from a blog | Stage the max-age, audit the subdomains, and only preload with sign-off. Removal is slow. |
| CSP enforced at once, which breaks checkout or analytics | Unknown inline scripts | Use Report-Only first, collect reports, then use nonces or hashes. |
| Malware "cleaned" and back within a week | Only the symptom files were removed, and the entry point stayed open | Find the vector (an outdated plugin, a leaked password, a writable upload dir that executes PHP). Patch it and rotate everything. |
| Requesting a Google review before the whole site is clean | Hurry | Google wants the whole site fixed. Repeated failed requests slow the review. |
| Backups stored on the same server | Convenience | Off-site and versioned. Ransomware and host failure take both copies otherwise. |
| A certificate expired despite "auto-renew" | The renewal hook failed silently, or DNS or the port changed | Monitor expiry (alert at 14 and 7 days), and dry-run the renewal (`certbot renew --dry-run`). |

## Verify before done

- Show before/after: PSI or CrUX p75 values, the Lighthouse medians, and `check_headers.sh` output for each host.
- `curl -sI http://<host>` shows a 301 to https. `openssl` shows the issuer and the expiry date.
- Hacked sites: the clean-scan output, the list of patched entry points, and the Search Console review status.
- The backup restore log, with the 3 key pages loading on staging.
- If any fix wasn't verified, list it under "Not verified".

## Handover

- `audit/<date>/` with the raw JSON and header dumps, plus a `report.md` (from `references/report-template.md`).
- Changed configs, each with a numbered backup of the original.
- A backup runbook (where, how often, how to restore) and the monitoring setup.
- For hacks: the incident summary, the rotated-credential checklist (names only, never values), and a hardening list.

## Examples

1. "Our WordPress shop scores 38 on mobile PageSpeed, fix it." → The agent takes a baseline, fixes LCP (hero image, cache, render-blocking resources), CLS (image dimensions) and INP (third-party trim), and delivers a before/after report with the medians.
2. "Chrome shows 'Not secure' and some pages have mixed content." → The agent fixes the certificate and renewal, the HTTP→HTTPS 301, rewrites the mixed content, and stages HSTS. Verified with curl and openssl.
3. "Google says our site may be hacked and shows Japanese spam pages." → Backup and evidence first, then the entry-point hunt, cleanup, credential rotation, patching, and a Search Console review request. Delivered with an incident summary.
4. "Set up proper backups for our site and prove they work." → 3-2-1 schedule, encryption, failure alerts, and a staging restore test with a log.

## References

- `references/core-web-vitals.md`: metric thresholds, diagnosis per metric, fix catalogue, measurement rules.
- `references/headers-tls.md`: header values, HSTS staging, CAA, certificate lifetime changes, server snippets.
- `references/malware-cleanup.md`: the hacked-site playbook, WordPress specifics, Google review.
- `references/report-template.md`: the before/after report.
- `references/sources.md`: the sources.
- `scripts/check_headers.sh`: prints the HSTS/security-header pass and fail for a URL or a saved header file.
