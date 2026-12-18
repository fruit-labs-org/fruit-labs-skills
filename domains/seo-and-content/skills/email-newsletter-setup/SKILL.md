---
name: email-newsletter-setup
description: Sets up an email newsletter that reaches the inbox and stays compliant: choosing a sending domain, SPF, DKIM and DMARC records, alignment, Gmail and Yahoo bulk sender requirements, Microsoft Outlook high-volume sender rules, one-click unsubscribe (RFC 8058 List-Unsubscribe-Post), spam complaint thresholds in Postmaster Tools, double opt-in signup, warm-up, optional BIMI, and a CAN-SPAM / GDPR / PECR compliance checklist for legal review. Use when the user asks to "set up a newsletter", "emails going to spam", "configure SPF DKIM DMARC", "Gmail bulk sender requirements", "add unsubscribe header", "deliverability", "BIMI logo", or "is my mailing list legal".
license: MIT
metadata:
  author: Fruit Labs
  domain: seo-and-content
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Email newsletter setup

Delivers a working, authenticated newsletter setup: DNS records published and verified, an aligned DMARC pass on a real test message, one-click unsubscribe working end to end, a consent-based signup flow, a warm-up plan and a monitoring routine. It meets the Gmail and Yahoo sender requirements (bulk tier: SPF + DKIM + DMARC at least `p=none` with alignment, one-click unsubscribe, spam rate below 0.3%, target below 0.1%), Microsoft's Outlook.com high-volume sender rules, RFC 7208 / 6376 / 8058 and RFC 9989 (DMARC). Legal items are structured for the user's lawyer to review, never presented as legal advice.

## Intake
1. **Email service provider (ESP)** and whether you also send from Google Workspace / Microsoft 365 or other tools (CRM, billing, helpdesk). Default: **list every service that sends as the domain before touching DNS**.
2. **Sending domain**: root domain or subdomain? Default: **a subdomain for marketing (e.g. `news.example.com`) with its own DKIM; keeps marketing reputation separate from staff and transactional mail**.
3. **List source and size**: how were addresses collected, how many, how old? Default: **only opted-in contacts; anything older than ~12 months without engagement gets a re-permission email or is left out**.
4. **Volume**: will you ever send ~5,000+ messages a day to Gmail (or 5,000+/day to Outlook.com)? Default: **design for bulk-sender rules from day one; Gmail bulk status is permanent once reached**.
5. **Audience location**: US, UK, EU/EEA, elsewhere. Default: **apply the strictest common structure (prior consent, clear identity, easy opt-out) and flag for legal review per market**.
6. **DNS access**: who can edit DNS and at which provider? Default: **user edits DNS; agent drafts exact records**.
7. **Brand logo in inbox (BIMI)?** Default: **later; only after DMARC enforcement is stable**.

## Output levels
- **quick**: record list for SPF/DKIM/DMARC with exact values to paste, plus the 10-item launch checklist.
- **standard** (default): quick + verified setup (test message headers show SPF/DKIM/DMARC pass and alignment), one-click unsubscribe test, double opt-in flow, Postmaster Tools set up, warm-up plan, compliance checklist for legal review.
- **detailed**: standard + DMARC report reading and the path to `p=quarantine`/`p=reject`, list hygiene rules, bounce/complaint handling, template accessibility check.
- **expert**: detailed + multi-stream architecture (marketing vs transactional subdomains/IPs), BIMI with certificate, ARC/forwarding considerations, deliverability incident runbook.
- Audience: **beginner** explains each record in one line; **pro** gets records and checks only; **client-ready** gets a setup doc with what changed, why, and what they must keep doing.

## Workflow
1. **Inventory senders.** Every service that sends with the domain in From: (ESP, Workspace/365, CRM, invoices, forms). Each needs SPF and/or DKIM aligned with the From domain. Run `python3 scripts/email_auth_lint.py --domain example.com --print-commands --selector <sel>` and have the user run the printed `dig` commands (read-only) to capture current records.
2. **SPF** (RFC 7208, at the sending domain): exactly one `v=spf1` TXT record; include each sender; ≤ 10 DNS-lookup terms across the whole include tree; end with `~all` during rollout, `-all` once complete. Never `+all`. Note: ESPs often use their own bounce (Return-Path) domain, so SPF alignment may fail; DKIM alignment then carries DMARC.
3. **DKIM** (RFC 6376): enable custom-domain signing in the ESP (d= your domain, not the ESP's); publish the selector TXT or CNAME it gives you; RSA 2048-bit where supported (1024 minimum).
4. **DMARC** (RFC 9989, at `_dmarc.<domain>`): start `v=DMARC1; p=none; rua=mailto:dmarc-reports@example.com`. Read aggregate reports 2–4 weeks; fix every legitimate source that fails; then `p=quarantine`, then `p=reject`. The old `pct=` tag is gone in RFC 9989; don't rely on it.
5. **Lint the values** before and after publishing: `python3 scripts/email_auth_lint.py --file records.txt` (offline; samples in `examples/`).
6. **Infrastructure checks**: sending IPs have forward-confirmed reverse DNS (PTR → hostname → same IP) — ESPs handle this on shared IPs; TLS for SMTP; messages follow RFC 5322 (one From:, valid Message-ID, Date).
7. **Unsubscribe**: marketing mail carries `List-Unsubscribe: <https://...>, <mailto:...>` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click` (RFC 8058: HTTPS POST, no login or confirmation page, both headers covered by the DKIM signature), plus a visible unsubscribe link in the body. Process within 48 hours (Gmail recommendation; Yahoo says within 2 days). Transactional mail is exempt from one-click, not from honesty.
8. **Signup and consent**: double opt-in (confirmation email before adding); record source, timestamp, IP-free proof of consent text shown; no pre-ticked boxes; separate consent per purpose where law requires. Never buy, rent or scrape lists.
9. **Postmaster Tools**: verify the domain in Google Postmaster Tools; watch spam rate (target < 0.1%, never ≥ 0.3%), authentication and delivery errors. Use Yahoo's and Microsoft's sender programs as available.
10. **Warm-up**: new domain/IP → start with the most engaged recipients, grow volume gradually over 2–4 weeks; stop and fix if complaints or bounces rise. (Ramp rates are practitioner guidance, not published by mailbox providers.)
11. **Send a real test** to Gmail, Yahoo and Outlook.com seed inboxes; open "Show original"/headers: `spf=pass`, `dkim=pass header.d=<your domain>`, `dmarc=pass`; one-click unsubscribe visible in Gmail; unsubscribe actually removes the address.
12. **Compliance checklist** (`references/consent-and-law.md`): fill it and hand it to the user's legal adviser before launch.
13. **Optional BIMI** after `p=quarantine` or `p=reject` at 100%: SVG Tiny PS logo, `default._bimi` record, VMC/CMC certificate for wide support.

## Quality bar
- [ ] One SPF record per name, ≤ 10 lookups in the full tree, no `+all` (RFC 7208).
- [ ] DKIM signs with d= aligned to the From: domain, key ≥ 1024 bits, 2048 preferred (Gmail/Yahoo guidelines, RFC 6376).
- [ ] DMARC record valid with `p=` at least `none` and `rua=` reporting; test message shows `dmarc=pass` (Gmail/Yahoo/Outlook bulk rules; RFC 9989).
- [ ] `List-Unsubscribe` + `List-Unsubscribe-Post: List-Unsubscribe=One-Click` present, DKIM-signed, and working (RFC 8058); visible body link; processed within 48 hours.
- [ ] Spam rate in Postmaster Tools below 0.3% always, target below 0.1%.
- [ ] Forward and reverse DNS valid for sending IPs; TLS in transit.
- [ ] Every contact has recorded consent (source, time, wording); double opt-in on public forms.
- [ ] Commercial emails show sender identity and a postal address and honour opt-outs (CAN-SPAM; equivalent rules elsewhere) — checklist signed off by a legal reviewer.
- [ ] Template: plain-text part, alt text on images, real text not images of text, readable without images (WCAG 2.2 SC 1.1.1 principles).

## Common mistakes
- **Two SPF records** (one from the old host, one from the ESP). Both fail with permerror. Fix: merge into one.
- **SPF include sprawl past 10 lookups.** Every SaaS tool adds an include. Fix: remove unused senders, move tools to subdomains, use DKIM alignment instead of SPF where the ESP uses its own Return-Path.
- **DKIM signed with the ESP's domain**, so DMARC fails alignment even though "DKIM pass" shows. Fix: set up custom-domain DKIM in the ESP.
- **Jumping straight to `p=reject`.** Invoices or helpdesk mail you forgot about start bouncing. Fix: `p=none` with reports first, fix sources, then step up.
- **Unsubscribe link that requires login or a "are you sure?" flow for one-click.** RFC 8058 POST must work without interaction. Fix: test with the ESP's one-click endpoint.
- **Importing an old list into a new ESP.** Spam traps and complaints sink the domain in a day. Fix: re-permission campaign or leave them out.
- **Using the root domain for cold or bulk marketing.** Staff email suffers when reputation drops. Fix: separate subdomain per stream.
- **Assuming p=none is "done".** It meets the minimum; spoofing protection starts at quarantine/reject.
- **Ignoring Microsoft.** Outlook.com junk-folders non-compliant high-volume mail since May 2025. Fix: same SPF/DKIM/DMARC discipline; check with Outlook.com seeds.

## Verify before done
1. Show linter output for the live record values (`email_auth_lint.py`, exit 0).
2. Show the test message headers from Gmail (and Outlook.com/Yahoo if available): SPF, DKIM (with `header.d`), DMARC pass and aligned.
3. Show the raw `List-Unsubscribe` and `List-Unsubscribe-Post` headers and confirm a test unsubscribe removed the seed address.
4. Show Postmaster Tools domain verification and the double opt-in confirmation email.
5. Confirm the compliance checklist is filled and sent for legal review.

## Handover
- `email-setup.md`: senders inventory, DNS records (before/after), DMARC rollout dates, warm-up plan.
- `records.txt` with live values and linter output.
- Compliance checklist (for legal review), consent wording, privacy notice link.
- Monitoring routine: weekly Postmaster Tools check, monthly DMARC report review, list hygiene rules (suppress hard bounces immediately, sunset unengaged contacts).

## Examples
1. "Set up our newsletter on our ESP with our domain example.com, we also use Google Workspace." → Sender inventory, SPF/DKIM/DMARC values, linter run, header verification steps, warm-up plan.
2. "Our newsletters started going to spam in Gmail." → Diagnosis: headers, alignment, Postmaster spam rate, list source, unsubscribe compliance; ranked fixes.
3. "What do I need for Gmail and Yahoo bulk sender rules?" → Requirement-by-requirement checklist with current numbers and how to prove each.
4. "We're in the UK and EU, can we email our customers?" → Consent structure (GDPR/PECR, soft opt-in concept), signup wording template, flagged for legal review.

## References
- `references/dns-records.md`: SPF/DKIM/DMARC/BIMI examples on example.com, rollout path, header reading; read at steps 2–6, 11, 13.
- `references/sender-requirements.md`: Gmail, Yahoo, Outlook.com rules with numbers and dates; read at steps 7, 9.
- `references/consent-and-law.md`: double opt-in, CAN-SPAM/GDPR/PECR structure, compliance checklist; read at steps 8, 12.
- `references/sources.md`: official URLs.
- `scripts/email_auth_lint.py`: offline SPF/DKIM/DMARC linter and dig command printer; samples in `examples/`.
