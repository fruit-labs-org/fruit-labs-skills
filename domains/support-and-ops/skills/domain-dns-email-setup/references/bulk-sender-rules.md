# Bulk-sender rules and DMARC rollout

Status checked 2026-12-18 on the official pages listed in `sources.md`. Mailbox providers change these; re-check before quoting thresholds to a client.

## Requirement matrix

| Requirement | Gmail all senders | Gmail > 5,000/day | Yahoo all | Yahoo bulk | Outlook > 5,000/day |
|---|---|---|---|---|---|
| SPF or DKIM | SPF **or** DKIM | SPF **and** DKIM | SPF or DKIM | SPF and DKIM | SPF pass **and** DKIM pass |
| DMARC | — | `p=none` or stricter, passing | — | `p=none`+, passing; `rua` strongly recommended | `p=none`+, aligned with SPF or DKIM (both preferred) |
| From alignment | — | SPF or DKIM domain aligns with From | — | relaxed alignment OK | yes |
| Forward + reverse DNS (PTR) | yes | yes | yes | yes | — |
| TLS for transmission | yes | yes | — | — | — |
| RFC 5322 format | yes | yes | RFC 5321/5322 | yes | — |
| Spam rate | < 0.3 % (target < 0.1 %) | < 0.3 % | < 0.3 % | < 0.3 % | hygiene expected |
| One-click unsubscribe | — | marketing/subscribed mail: RFC 8058 headers + visible link | — | one-click header; honour in 2 days | functional unsubscribe link expected |
| Effective | 1 Feb 2024 | 1 Feb 2024 | 2024 | 2024 | Junk routing from 5 May 2025; rejection (`550 5.7.515`) at a date to be announced |

Gmail DKIM: ≥ 1024-bit required for personal Gmail recipients, 2048 recommended. Outlook: Safe Sender lists do not bypass enforcement.

## One-click unsubscribe headers (RFC 8058)
```
List-Unsubscribe: <https://<domain>/u/<token>>, <mailto:unsubscribe@<domain>?subject=unsub-<token>>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```
The HTTPS URL must accept a POST with body `List-Unsubscribe=One-Click` and unsubscribe without further clicks. Both headers must be covered by the DKIM signature.

## DMARC rollout plan (template)
| Week | Record | Exit criterion |
|---|---|---|
| 0 | `v=DMARC1; p=none; rua=mailto:dmarc@<domain>; fo=1` | Reports arriving |
| 1–4 | same | Every legitimate source identified; ≥ 98 % of legitimate volume passes aligned |
| 4–6 | `p=quarantine` (optionally first `t=y` test mode) | No legitimate mail in recipients' spam; reports clean |
| 6–10 | `p=reject; sp=reject` | Stable 2+ weeks |
| later | add `np=reject` (non-existent subdomains, RFC 9989) | — |

Note: RFC 9989 (May 2026) obsoletes RFC 7489 and removes `pct`. Receivers may still honour `pct` for a while; don't depend on it for new rollouts.

## Reading aggregate (rua) reports
- They are daily XML (gzip/zip) per receiver. Use a report viewer/parser rather than reading XML by hand.
- For each source IP group ask: is it ours? Does DKIM pass with `d=<domain>`? Does SPF pass with an aligned Return-Path?
- Unknown IPs failing everything are usually spoofing: that is what `reject` stops.
- Forwarders (mailing lists, university forwarding) break SPF; DKIM usually survives unless the list modifies the body/subject. ARC helps receivers, you can't fix it from your side.

## Gmail Postmaster Tools
Add the domain (DNS TXT verification) to watch spam rate, authentication rate and compliance status. Spam rate is calculated from Gmail users' reports.
