# Software solutions cheatsheet

## Every project
- Intake the purpose in one sentence; cut anything that doesn't serve it.
- Secrets live in env vars (`STRIPE_SECRET_KEY`, `WHATSAPP_TOKEN`); nothing secret ships in a client package, extension or firmware image.
- Verify every inbound webhook (HMAC/Ed25519/secret header) and make handlers idempotent.
- Nothing is done without proof: lint output, test run, real-device or real-printer check.

## WordPress plugin
- Prefix everything; `defined( 'ABSPATH' ) || exit;` on every PHP file.
- Sanitize in (`sanitize_text_field( wp_unslash() )`), escape out (`esc_html/attr/url`), `$wpdb->prepare()` always.
- Nonce **and** `current_user_can()` on every state change; REST routes need a real `permission_callback`.
- `vendor/bin/phpcs --standard=WordPress .` and `wp plugin check <slug>` clean before release.
- readme.txt `Stable tag` = SVN tag; `Tested up to` = current major (7.0 in 2026); core PHP minimum 7.4.

## Chrome extension (MV3)
- Service worker: listeners at top level; state in `chrome.storage`; idle stop after ~30 s.
- `activeTab` + `scripting` beats `<all_urls>`; optional permissions for extras.
- No remote code (Blue Argon), no obfuscation (Red Titanium), no unused permissions (Purple Potassium).
- Privacy tab answers must match the code; privacy policy for any user data.
- `python3 scripts/mv3_lint.py dist/` → 0 errors; test after stopping the worker.
- Firefox: `background.scripts`, `gecko.id`, `data_collection_permissions` for new add-ons.

## Chat bots
- Official APIs only — never unofficial WhatsApp libraries or self-bots.
- Ack webhooks fast, process from a queue, dedupe by update/message id.
- Telegram: `setWebhook` + `secret_token`; respect `retry_after`.
- Discord: interactions need no privileged intents; reply within 3 s or defer; intent review now triggered at >10,000 users.
- WhatsApp: free-form only within 24 h of the user's last message; templates outside; opt-in recorded; honest categories.
- WhatsApp pricing is per delivered message; since 1 Oct 2026 service/utility messages in the window are billable after 1,000 free service messages per number per month.
- WhatsApp Business API is not a channel for general-purpose AI assistants (since 15 Jan 2026); business-specific AI support is fine.

## Course platforms
- Creator → hosted; WordPress site → LMS plugin; institution → Moodle 5.x; MOOC → Open edX; unique product → custom.
- Enrol by payment webhook, never by redirect.
- Video via HLS + CDN + signed URLs; captions on everything.
- Save progress server-side every 10–15 s; resume across devices.
- New tracked content: cmi5; legacy: SCORM 1.2; tools into school LMSs: LTI 1.3.
- WCAG 2.2 AA: target size 24×24, focus visible, no drag-only, accessible auth.

## Billing / POS
- No floats for money; one rounding function; JSON money as strings.
- Posted invoices are immutable; fix with credit/debit notes.
- Gap-free number per series in the posting transaction; per-device prefixes offline.
- Stock = sum of movements; nightly reconciliation.
- India: rule 46 fields, invoice no. ≤16 chars, HSN 4/6 digits by turnover, IRN + QR above INR 5 crore, 30-day IRP limit at INR 10 crore+.
- Malaysia: SST reg. no. + tax per line; MyInvois UUID + QR; threshold changed repeatedly — check LHDN.
- `python3 scripts/invoice_check.py inv.json --profile in-gst|my-sst`; accountant signs off before go-live.

## ESP32 / IoT
- IDF v5.5 for products (v6.0 has breaking changes); Arduino-ESP32 3.3.x on IDF 5.5; PlatformIO needs pioarduino for core 3.x.
- Two OTA slots with ≥25 % headroom; rollback on; app marks itself valid after self-test.
- Secure boot V2 + flash encryption release mode in production; eFuses are one-way — rehearse.
- TLS with verification; per-device credentials; no default passwords (EN 303 645, PSTI, EN 18031).
- Backoff with jitter on reconnect; watchdogs on; log reset reasons.
- Battery: measure, then compute `capacity × 0.8 / avg_current`.
- CRA: vulnerability reporting from 11 Sep 2026; full obligations 11 Dec 2027.
