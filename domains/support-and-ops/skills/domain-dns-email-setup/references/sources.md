# Sources (checked 2026-12-18)

## Verified by reading the page on 2026-12-18
- Gmail email sender guidelines (all senders vs > 5,000/day, 0.1 %/0.3 % spam rate, RFC 8058 one-click, DKIM ≥ 1024 / 2048 recommended, 1 Feb 2024): https://support.google.com/a/answer/81126
- Yahoo sender best practices (SPF+DKIM, DMARC p=none+, relaxed alignment, unsubscribe honoured within 2 days, < 0.3 %): https://senders.yahooinc.com/best-practices/
- Microsoft Outlook high-volume sender requirements (> 5,000/day, Junk from 5 May 2025, future reject `550 5.7.515`): https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730
- Let's Encrypt lifetime reduction (45-day `tlsserver` profile 13 May 2026; 64 days 10 Feb 2027; 45 days 16 Feb 2028; use ARI, don't renew manually): https://letsencrypt.org/2025/12/02/from-90-to-45/
- DMARCbis published as RFC 9989 (May 2026), obsoletes RFC 7489 and RFC 9091; `pct` removed, `np`, `psd`, `t` tags, DNS tree walk: https://datatracker.ietf.org/doc/draft-ietf-dmarc-dmarcbis/
- BIMI prerequisites (DMARC enforcement at 100 %, SVG Tiny PS, VMC/CMC, `default._bimi` record): https://bimigroup.org/implementation-guide/

## Standards (stable, cited by number)
- RFC 7208 SPF (one record §3.2, 10-lookup limit and void lookups §4.6.4): https://www.rfc-editor.org/rfc/rfc7208
- RFC 6376 DKIM: https://www.rfc-editor.org/rfc/rfc6376
- RFC 8301 DKIM crypto update (RSA ≥ 1024 required, 2048 recommended): https://www.rfc-editor.org/rfc/rfc8301
- RFC 8463 Ed25519 for DKIM: https://www.rfc-editor.org/rfc/rfc8463
- RFC 7489 DMARC (historical, obsoleted by RFC 9989): https://www.rfc-editor.org/rfc/rfc7489
- RFC 8058 one-click unsubscribe: https://www.rfc-editor.org/rfc/rfc8058
- RFC 8461 MTA-STS: https://www.rfc-editor.org/rfc/rfc8461
- RFC 8460 SMTP TLS Reporting: https://www.rfc-editor.org/rfc/rfc8460
- RFC 8659 CAA: https://www.rfc-editor.org/rfc/rfc8659
- RFC 7505 null MX: https://www.rfc-editor.org/rfc/rfc7505
- RFC 2181 §10.3 (MX must not point to a CNAME): https://www.rfc-editor.org/rfc/rfc2181
- RFC 6797 HSTS: https://www.rfc-editor.org/rfc/rfc6797
- RFC 8555 ACME, RFC 9773 ACME Renewal Information (ARI): https://www.rfc-editor.org/rfc/rfc8555

## Provider docs (record values change per tenant: always copy from the console)
- Google Workspace MX values: https://support.google.com/a/answer/174125
- Google Workspace DKIM: https://support.google.com/a/answer/174124
- Microsoft 365 DNS records: https://learn.microsoft.com/en-us/microsoft-365/enterprise/external-domain-name-system-records
- Microsoft 365 DKIM: https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dkim-configure
- Zoho Mail DNS setup: https://www.zoho.com/mail/help/adminconsole/domain-verification.html

## Not verified this session (web search quota ran out) - treat as "check before quoting"
- Whether Gmail has since announced a date for rejecting non-compliant bulk mail or a DMARC quarantine enforcement date (the Gmail page mentions it is coming, no date).
- Whether Outlook has set the rejection date.
- Microsoft's newer DNSSEC-capable MX hostnames for Exchange Online: exact rollout status.
- ICANN Transfer Policy 60-day lock details after a registrant change (confirm with the registrar).
- RFC 9773 number for ARI: recalled, not re-checked on this date.
- Provider doc URLs in the "Provider docs" block were not re-opened this session.
