---
name: domain-dns-email-setup
description: Sets up or audits a domain end to end - registration or transfer, DNS records (A, AAAA, CNAME, MX, TXT, CAA), HTTPS certificates with auto-renew, business email (Google Workspace, Microsoft 365, Zoho and similar), and mail authentication (SPF, DKIM 2048-bit, DMARC rollout to reject, MTA-STS, TLS-RPT, optional BIMI) that meets Gmail, Yahoo and Outlook bulk-sender rules. Use when the user says "set up my domain", "connect email to my domain", "emails go to spam", "add SPF/DKIM/DMARC", "move DNS", "transfer my domain", "SSL expired", or wants a read-only DNS/email health check with dig.
license: MIT
metadata:
  author: Fruit Labs
  domain: support-and-ops
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Domain, DNS and business email setup

You get a domain that resolves correctly, serves HTTPS with automatic renewal, and sends and receives business email that passes SPF, DKIM and DMARC with alignment. The result meets RFC 7208 (SPF), RFC 6376 + RFC 8301 (DKIM), RFC 9989 (DMARC, which replaced RFC 7489 in May 2026), RFC 8461/8460 (MTA-STS, TLS-RPT), RFC 8659 (CAA) and the bulk-sender rules of Gmail, Yahoo and Outlook, proven with a read-only `check_mail_dns.sh` report.

## Intake

| # | Question | Default if "you decide" |
|---|---|---|
| 1 | Domain name, registrar, and where DNS is hosted now (registrar, Cloudflare, host)? | Keep the current registrar; host DNS at a provider with an API and DNSSEC (e.g. Cloudflare DNS) |
| 2 | Email provider: Google Workspace, Microsoft 365, Zoho Mail, other, or none? | Google Workspace for small teams already on Google; Microsoft 365 if they live in Office |
| 3 | Which services send mail as the domain? (newsletter tool, CRM, helpdesk, website forms, invoicing) | Inventory them in step 2; each one needs SPF or DKIM aligned to the domain |
| 4 | Will any sender exceed 5,000 messages/day to Gmail, Yahoo or Outlook? | Assume yes for marketing tools: full bulk-sender checklist |
| 5 | Is the domain live with mail flowing today (migration) or brand new? | Live → change in stages with low TTLs and a rollback note |
| 6 | Where is the website hosted, and who issues the certificate? | Host's automatic Let's Encrypt (ACME); CAA allows that CA only |

## Output levels

- **quick**: run `scripts/check_mail_dns.sh <domain>`, list the top 3 fixes with exact record values.
- **standard** (default): full record plan (table of host/type/value/TTL), applied and verified; DMARC at `p=none` with reports and a dated plan to `reject`.
- **detailed**: + sender inventory with per-sender alignment, MTA-STS (`testing` mode) + TLS-RPT, CAA, DNSSEC, registrar lock, renewal calendar.
- **expert**: + DMARC enforcement completed (`reject`), DKIM rotation runbook, subdomain split for marketing (`news.<domain>`), BIMI readiness, monitoring alerts.
- Audience: `beginner` (explain each record in one line, click-paths in the provider UI), `pro` (zone-file snippets only), `client-ready` (record plan + before/after check report + renewal dates, no jargon).

## Workflow

1. **Snapshot before touching anything.** Export the current zone (provider export, or `dig +noall +answer <domain> ANY` is unreliable: query each type). Run `scripts/check_mail_dns.sh <domain> [selector...] > before.txt`. Note MX, SPF, DKIM selectors and TTLs. Never delete a record you can't explain until mail flow is confirmed.
2. **Inventory senders.** Ask for, or find in mail headers (`Authentication-Results`, `DKIM-Signature: d=`, `Return-Path`), every service sending as `@<domain>`. Each must reach DMARC pass by **either** SPF aligned (Return-Path domain = From domain or its subdomain) **or** DKIM aligned (`d=` = From domain). Prefer DKIM: it survives forwarding; SPF does not.
3. **Registration / transfer** (if asked; checklist in `references/records-and-registrar.md`): registrar lock on, auto-renew on, contact email on a different domain, 2FA on the registrar account, WHOIS privacy. Transfer: unlock, get auth code, lower TTLs a day ahead, copy the zone to the new DNS host **before** changing nameservers, keep DNSSEC off during the move (or migrate DS records carefully), expect up to 5–7 days and a possible 60-day lock after a registrant change (ICANN policy; verify with the registrar).
4. **Web records.** Apex `A`/`AAAA` (or provider "CNAME flattening/ALIAS"), `www` as `CNAME` to the host; never a CNAME at the apex or alongside other records at the same name. `CAA 0 issue "letsencrypt.org"` (plus any other CA you use) and `CAA 0 iodef "mailto:security@<domain>"`.
5. **HTTPS.** Let the host or an ACME client (certbot, Caddy, Traefik, cert-manager) issue and renew. Let's Encrypt is moving lifetimes down: 45-day certs on the opt-in profile from 13 May 2026, 64 days by default from 10 Feb 2027, 45 days from 16 Feb 2028. So: automate renewal, prefer an ACME client with ARI, never renew by hand, alert at 20 days left. HSTS only after every subdomain serves HTTPS: start `max-age=300`, then `31536000`; add `includeSubDomains`/`preload` only when sure (preload is hard to undo).
6. **Email provider records.** Use the provider's admin console values exactly (`references/provider-records.md`): MX hosts and priorities, the verification TXT, autodiscover CNAMEs (Microsoft). Set MX TTL to 300–3600 during the move. If the domain never receives mail publish null MX `0 .` (RFC 7505) and `v=spf1 -all`.
7. **SPF** — exactly one `TXT` starting `v=spf1` at the apex:
   - `v=spf1 include:<provider> include:<sender2> -all` (or `~all` while still discovering senders).
   - Max **10 DNS-querying terms** (`include`, `a`, `mx`, `ptr`, `exists`, `redirect`, counted recursively) and max 2 void lookups, else `permerror`. `ip4`/`ip6`/`all` don't count. The script counts them.
   - Over the limit: move bulk tools to their own subdomain (`news.<domain>`), drop unused includes, rely on aligned DKIM. Avoid "SPF flattening" to IPs unless it is automated; vendor IPs change.
8. **DKIM** — generate in each provider's console, 2048-bit RSA (Gmail requires ≥1024 and recommends 2048; RFC 8301 forbids <1024). Publish the TXT (split long values into 255-char strings; most UIs do this) or the CNAMEs the vendor gives, then **turn signing on** in the console (common miss). Each sender gets its own selector.
9. **DMARC** — `_dmarc.<domain>` TXT, staged:
   - Week 0: `v=DMARC1; p=none; rua=mailto:dmarc@<domain>; fo=1` (external `rua` mailbox needs the receiving domain to publish `<domain>._report._dmarc.<their-domain>` authorisation).
   - Read aggregate reports 2–4 weeks (a DMARC report viewer or parser); fix every legitimate source until ≥ 98–99 % passes aligned.
   - Then `p=quarantine`, 2–4 weeks; then `p=reject`. RFC 9989 removed `pct`; use `t=y` (test mode) instead of partial percentages. Add `sp=` for subdomains and `np=reject` for non-existent subdomains when ready.
   - Bulk senders (> 5,000/day): Gmail, Yahoo and Outlook require SPF **and** DKIM pass, DMARC at least `p=none`, From aligned with SPF or DKIM, plus one-click unsubscribe (RFC 8058 headers) and spam rate under 0.3 % (Gmail, Yahoo; Gmail target 0.1 %). Details: `references/bulk-sender-rules.md`.
10. **Transport security (detailed+).** MTA-STS: TXT `_mta-sts.<domain>` = `v=STSv1; id=<yyyymmddhhmm>`, policy file at `https://mta-sts.<domain>/.well-known/mta-sts.txt` with `mode: testing`, every MX listed, `max_age: 86400`; switch to `enforce` after TLS-RPT (`_smtp._tls` TXT `v=TLSRPTv1; rua=mailto:tls-reports@<domain>`) shows clean weeks. Bump `id` on every policy change.
11. **BIMI (optional, expert).** Needs DMARC `quarantine`/`reject` at 100 % on the org domain, an SVG Tiny PS logo, and usually a VMC (trademark) or CMC certificate; `default._bimi` TXT `v=BIMI1; l=<svg-url>; a=<pem-url>`.
12. **Verify** (below), then write the handover. Raise TTLs back to 3600+ once stable.

## Quality bar

- [ ] Exactly one SPF record; ≤ 10 DNS lookups; ends `-all` or `~all`; no `+all`, no `ptr` (RFC 7208 §4.6.4, §5.5)
- [ ] Every sending service DKIM-signs with `d=<domain>` (or subdomain), RSA ≥ 2048 or Ed25519 (RFC 6376, RFC 8301)
- [ ] DMARC record valid, `rua` set and received, policy dated plan to `reject` (RFC 9989)
- [ ] Test message to Gmail shows `spf=pass dkim=pass dmarc=pass` in "Show original"
- [ ] Bulk senders: one-click unsubscribe headers, unsubscribe honoured ≤ 2 days (Yahoo), spam rate < 0.3 % in Postmaster Tools
- [ ] MX hosts resolve, are not CNAMEs, and match the provider's documented values
- [ ] Sending IPs have matching forward and reverse DNS (provider-managed for SaaS mail)
- [ ] HTTPS valid on apex and `www`, renewal automated, expiry alert set, `http://` → `https://`
- [ ] CAA lists only the CAs in use (RFC 8659); registrar lock, auto-renew and 2FA on
- [ ] MTA-STS policy reachable over HTTPS and lists all MX (if deployed); TLS-RPT reports arriving

## Common mistakes

- **Two SPF records** (one per vendor). Both fail with permerror. Fix: merge into one `v=spf1` record.
- **SPF over 10 lookups** after adding a CRM. Silent permerror, mail starts going to spam weeks later. Fix: count with the script on every change; move marketing to a subdomain.
- **DKIM record published but signing never switched on** in Google Admin / Microsoft Defender. Fix: send a test and read `DKIM-Signature` in the headers.
- **Jumping straight to `p=reject`.** Invoices from the accounting tool vanish. Fix: `p=none` + reports first; enforce only when every legitimate source aligns.
- **SPF passes but DMARC fails.** The vendor uses its own Return-Path domain, so SPF isn't aligned. Fix: custom bounce/Return-Path domain at the vendor, or aligned DKIM.
- **Changing nameservers before copying the zone.** Mail stops for hours. Fix: recreate every record at the new DNS host, compare with `dig @new-ns`, then switch.
- **CNAME at the apex or next to MX/TXT.** Breaks mail. Fix: ALIAS/flattening or A records.
- **HSTS preload added early.** A subdomain on plain HTTP becomes unreachable for months. Fix: short `max-age` first, preload last.
- **Manual certificate renewal.** With 45-day lifetimes coming, manual is an outage on a timer. Fix: ACME automation + expiry monitoring.
- **`rua` to an outside domain without authorisation.** Reports silently dropped. Fix: authorisation record, or a mailbox on the same domain.

## Verify before done

Show this output to the user:
1. `scripts/check_mail_dns.sh <domain> <selector>...` → 0 FAIL; every WARN explained or accepted.
2. Query an outside resolver too: `RESOLVER=1.1.1.1 scripts/check_mail_dns.sh <domain>` and `dig @8.8.8.8 +short TXT _dmarc.<domain>` (catches stale caches and split-horizon mistakes).
3. Send a test from each sending service to a Gmail and an Outlook mailbox; paste the `Authentication-Results` line showing `spf=pass`, `dkim=pass` with `header.d=<domain>`, `dmarc=pass`.
4. `curl -sI http://<domain>` redirects; `curl -svI https://<domain> 2>&1 | grep 'expire date'` shows a future date; renewal job or host setting shown.
5. First DMARC aggregate report received (or scheduled check date written in handover).
6. Compare `after.txt` with `before.txt`; nothing removed that was in use.

## Handover

- Record plan (host, type, value, TTL, purpose) and the before/after `check_mail_dns.sh` reports
- Sender inventory with how each aligns (SPF / DKIM selector)
- DMARC rollout calendar with dates for `quarantine` and `reject`, and who reads reports
- Renewal dates: domain, certificates (automated), DKIM key rotation (yearly suggested)
- Where accounts live (registrar, DNS host, mail admin) by name only; credentials stay in the owner's password manager

## Examples

1. "Set up Google Workspace email on mybakery.com, DNS is at the registrar." → MX/verification/DKIM records, SPF `include:_spf.google.com -all`, DMARC `p=none` with reports, test mail headers shown.
2. "Our newsletter emails go to spam since last month." → audit run, finds SPF over 10 lookups and unaligned Return-Path; fixes with a `news.` subdomain and vendor DKIM; adds one-click unsubscribe check.
3. "Move my domain from registrar A to registrar B without breaking email." → zone export, TTLs lowered, zone recreated, `dig @new-ns` comparison, nameserver switch, post-move audit.
4. "Just check example.org's email security and tell me what's wrong." → quick level: script output plus 3 prioritised fixes with exact record values.

## References

- `references/records-and-registrar.md`: record types, TTL strategy, transfer and DNSSEC checklist. Read for any registrar or DNS host move.
- `references/provider-records.md`: Google Workspace, Microsoft 365, Zoho record patterns and console paths. Read when connecting a mail provider.
- `references/bulk-sender-rules.md`: Gmail, Yahoo, Outlook requirements, DMARC rollout and report reading. Read when anyone sends marketing or > 5,000/day.
- `references/sources.md`: every standard and official page cited, with what was verified.
- `scripts/check_mail_dns.sh`: read-only audit (dig + one HTTPS GET). `check_mail_dns.sh <domain> [dkim-selector ...]`.
