# Forms and analytics

## Form architecture

```
browser form ──POST──▶ server endpoint (Worker / route handler / API)
                        1. parse + validate (schema, length limits)
                        2. honeypot field empty?        else 200 + drop silently
                        3. Turnstile siteverify success? else 400
                        4. rate limit (IP / email)       else 429
                        5. store row (DB / KV / sheet)
                        6. send email via provider (Reply-To = visitor)
                        7. return JSON { ok: true }
```

Client: disable the button and show a spinner while sending; on response, replace with a success message or show field errors. Announce via an `aria-live="polite"` region. Keep the form usable without JS where cheap (plain POST + redirect to `/thanks`).

## Validation

- Validate on the server with a schema (Zod in TS, Pydantic in Python). Client validation is UX only.
- Limits: name ≤ 100, email ≤ 254 chars, message ≤ 5,000. Strip control characters. Never put user input into email headers except `Reply-To` after validation (header injection).
- Escape user input in the notification email HTML.

## Cloudflare Turnstile (verified facts)

- Client widget returns a token; the form sends it as `cf-turnstile-response`.
- Server POSTs to `https://challenges.cloudflare.com/turnstile/v0/siteverify` with `secret` (env `TURNSTILE_SECRET_KEY`), `response` (token), optional `remoteip` and `idempotency_key`.
- Tokens are single-use; a second validation returns `timeout-or-duplicate`. Tokens are at most 2048 chars.
- The widget alone does not protect anything: server validation is mandatory. Never ship the secret to the client.
- Check `success === true` and, if you set one, that `action` matches.

## Email deliverability (Gmail sender guidelines)

- All senders: SPF or DKIM. Bulk senders (5,000+/day to Gmail): SPF **and** DKIM **and** DMARC, plus one-click unsubscribe for marketing mail.
- Keep user-reported spam rate under 0.1 %; never reach 0.3 %.
- For a contact form: send from `forms@<your-domain>` via a transactional provider, set DKIM/SPF records the provider gives you, add `_dmarc` TXT (`v=DMARC1; p=none; rua=mailto:<reports-address>` to start, tighten to `quarantine` later).

## Analytics decision guide

| Need | Use | Consent banner? |
|---|---|---|
| Page views, referrers, one conversion | Plausible / Umami / Cloudflare Web Analytics (cookieless) | Usually not needed for analytics alone; confirm with the user's legal adviser for their jurisdiction |
| Google Ads conversion, remarketing, GA4 audiences | GA4 + Google tag with Consent Mode v2 | Yes, for EEA/UK visitors |

### Consent Mode v2 essentials

- Four signals: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Default all to `denied` before any Google tag fires; update to `granted` only after the user opts in.
- For EEA traffic Google requires consent signals for measurement, ad personalization and remarketing; `ad_user_data` and `ad_personalization` must both be granted for personalised ads.
- Reject must be as easy as accept (one click, same prominence).

This is a checklist, not legal advice: the user should confirm privacy-law obligations (GDPR, UK GDPR, ePrivacy, CCPA/CPRA, local laws) with a qualified professional.
