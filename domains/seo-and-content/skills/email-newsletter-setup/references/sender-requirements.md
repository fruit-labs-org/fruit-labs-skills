# Mailbox provider sender requirements (checked 2026-12-18)

## Gmail (personal @gmail.com / @googlemail.com recipients)
All senders:
- SPF or DKIM for the sending domain.
- Valid forward and reverse DNS (PTR) for sending IPs.
- TLS for transmission.
- Spam rate in Postmaster Tools below 0.3%.
- Messages formatted per RFC 5322; don't impersonate Gmail From: headers.

Bulk senders (close to 5,000+ messages to personal Gmail accounts in 24 hours; status is permanent once reached):
- SPF **and** DKIM **and** DMARC (policy may be `none`).
- From: domain aligned with SPF or DKIM domain.
- Marketing/subscribed mail: one-click unsubscribe (`List-Unsubscribe-Post: List-Unsubscribe=One-Click` + `List-Unsubscribe: <https://…>`) and a clearly visible unsubscribe link in the body. Transactional mail (password resets, confirmations) is excluded.
- Honour unsubscribes within 48 hours (Google recommendation; not honouring can block mitigation support).
- DKIM keys ≥ 1024 bits; 2048 recommended.
- Spam rate: keep below 0.1%; never reach 0.3%. Mitigation requires < 0.3% for 7 consecutive days.

Timeline: requirements from February 2024; one-click deadline 1 June 2024 for existing unsubscribe links; stronger enforcement with temporary and permanent rejections from November 2025. Unauthenticated mail may be rejected with `5.7.26`.

## Yahoo
All senders: SPF or DKIM; spam rate below 0.3%; valid forward/reverse DNS; RFC 5321/5322 compliance.
Bulk senders: SPF **and** DKIM; DMARC at least `p=none` and passing; relaxed alignment acceptable; `rua` strongly recommended; one-click unsubscribe (RFC 8058 POST highly recommended, mailto acceptable) plus a visible body link; honour unsubscribes within 2 days; spam rate below 0.3% (measured on inbox-delivered mail); DKIM key ≥ 1024 bits recommended.

## Microsoft Outlook.com consumer (outlook.com, hotmail.com, live.com)
High-volume senders (over 5,000 emails per day):
- SPF must pass; DKIM must pass; DMARC at least `p=none` aligned with SPF or DKIM (both preferred).
- Recommended: valid From/Reply-To that can receive replies, visible unsubscribe link, list hygiene and bounce handling, accurate subjects, consent.
- Enforcement from 5 May 2025: non-compliant mail goes to Junk; rejection with `550; 5.7.515 Access denied, sending domain … does not meet the required authentication level` announced for a later date (check the Microsoft post for the current state). Safe Sender entries don't bypass enforcement.

## What to monitor
| Tool | What | How often |
|---|---|---|
| Google Postmaster Tools | Spam rate, compliance status, auth, delivery errors | Weekly; daily during warm-up |
| DMARC aggregate reports | Unknown/failing sources | Weekly during rollout, then monthly |
| ESP dashboard | Bounces, complaints (feedback loops), unsubscribes | Every send |
| Seed inbox tests | Placement and header pass | Major template/infra changes |

Re-check these pages before every client setup: providers change rules with little notice.
