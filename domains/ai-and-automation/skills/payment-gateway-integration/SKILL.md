---
name: payment-gateway-integration
description: Integrates online payments with Stripe, Razorpay, PayPal or ToyyibPay the safe way. Covers server-side order creation, hosted or embedded checkout, webhook and callback signature verification (Stripe-Signature, X-Razorpay-Signature plus payment signature, PayPal verify-webhook-signature, ToyyibPay hash plus getBillTransactions), idempotency keys, sandbox testing, refunds, daily reconciliation, and choosing the lowest PCI DSS v4.0.1 scope (SAQ A vs A-EP vs D). Use when the user asks to "add payments", "accept cards/UPI/FPX", connect a payment gateway, fix "paid but order not updated", handle refunds, or asks about webhooks or PCI for a checkout.
license: MIT
metadata:
  author: Fruit Labs
  domain: ai-and-automation
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Payment gateway integration

You deliver a checkout where the server, not the browser, decides what was paid. Every paid order is confirmed by a verified webhook or a server-side status call. Retries never double-charge or double-fulfil, and the books reconcile with the gateway's settlement report every day. Card data never touches your servers, so PCI scope stays at the lowest SAQ the design allows.

## Intake

1. **Gateway(s) and countries?** Default: Stripe for global cards, Razorpay for India (cards/UPI/netbanking), ToyyibPay for Malaysia FPX, and PayPal when buyers expect it. Pick one primary gateway and don't build two on day one.
2. **One-off, subscription or marketplace split?** Default: one-off payments. Subscriptions and splits change the data model, so ask early.
3. **Checkout style?** Default: hosted or redirect (Stripe Checkout, Razorpay Standard Checkout, PayPal buttons, ToyyibPay bill page). It gives the smallest PCI scope and the least code.
4. **What happens after payment?** Examples: mark the invoice paid, release a booking, send a download. Default: fulfil only from the verified webhook handler, never from the success-page redirect.
5. **Refund policy and who can refund?** Default: full or partial refunds from the admin panel by the `finance` role only, logged in the audit log.
6. **Stack and hosting?** Default: the existing backend. Webhooks need a public HTTPS URL, and local testing goes through the gateway CLI or sandbox.

## Output levels

- **quick**: hosted checkout link/button + webhook handler that verifies the signature and marks the order paid. Sandbox only.
- **standard** (default): quick + server-side order creation, idempotency, event dedupe table, refunds, test matrix, go-live checklist.
- **detailed**: standard + daily reconciliation job, dispute/chargeback handling, multi-currency notes, admin views, alerting.
- **expert**: detailed + multi-gateway abstraction, PCI SAQ mapping with evidence folder, key rotation runbook, load and failure-injection tests.

Audience switch:
- **beginner**: explain "order → pay → webhook → fulfil" with a sequence diagram, and explain why the redirect alone isn't proof.
- **pro**: code, schemas and the test matrix.
- **client-ready**: a one-page flow, what the client must set up in each dashboard (KYC, webhook URL, keys), go-live steps, and a note to confirm PCI SAQ with their acquirer.

## Workflow

1. **Pick the integration shape** (`references/pci-scope.md`). Fully hosted or redirect is the SAQ A path. A merchant-built form posting card data, or a JS-generated card form, is the SAQ A-EP path. Card numbers on your server means SAQ D, so don't.
2. **Data model.**
   - `orders(id, amount_minor, currency, status, gateway, gateway_order_id, idempotency_key, created_at)`
   - `payments(id, order_id, gateway_payment_id UNIQUE, status, amount_minor, raw_event_id)`
   - `webhook_events(gateway, event_id UNIQUE, received_at, processed_at, payload_hash)`
   - Store money as integer minor units. Never use floats.
3. **Create the order server-side.** Compute the amount from your DB prices, not from the client. Send an idempotency key (Stripe `Idempotency-Key` header, UUIDv4) or your own unique `receipt` / `billExternalReferenceNo`. Store the gateway's order ID before redirecting.
4. **Checkout.**
   - **Stripe:** Checkout Session or Payment Element.
   - **Razorpay:** pass the `order_id` to Checkout. Payments without an order can't be captured and are refunded automatically.
   - **PayPal:** create the order server-side, then capture server-side.
   - **ToyyibPay:** `createBill` with amounts in cents. It returns HTTP 200 even on failure, so parse the body.
5. **Verify every notification** (`references/webhook-verification.md`, demo `scripts/verify_webhook_sig.py`).
   - **Stripe:** `Stripe-Signature`. Compute HMAC-SHA256 of `t + "." + raw_body` and check it against any `v1`. Use a 5-minute tolerance and ignore `v0`.
   - **Razorpay webhook:** `X-Razorpay-Signature` is the HMAC-SHA256 of the raw body with the webhook secret. Dedupe on `x-razorpay-event-id`.
   - **Razorpay checkout handler:** compute HMAC-SHA256 of `server_order_id + "|" + razorpay_payment_id` with the key secret. Use *your stored* order ID, never the echoed one.
   - **PayPal:** POST to `/v1/notifications/verify-webhook-signature` with the five transmission headers, your `webhook_id` and the event exactly as received. Accept only `verification_status == "SUCCESS"`.
   - **ToyyibPay:** check the callback `hash == MD5(userSecretKey + status + order_id + refno + "ok")`, then confirm with `getBillTransactions` before fulfilling.
6. **Process idempotently.** Insert into `webhook_events` (unique `event_id`). On conflict, return 200 and stop. Return 2xx fast and do the heavy work in a queue. Events arrive out of order, so drive state from the current object (re-fetch it if unsure), not from arrival order.
7. **Fulfil once.** Fulfil in a transaction with `UPDATE orders SET status='paid' WHERE id=? AND status='pending'`, and act only if exactly 1 row changed.
8. **Refunds.** Call the refund server-side with an idempotency key, record a `refunds` row, and wait for the refund webhook to mark it final. Partial refunds must never total more than the captured amount (enforce in the DB).
9. **Reconcile daily** (`references/reconciliation-refunds.md`). Match gateway settlement or balance transactions against `payments` by gateway ID. Report missing, extra, amount-mismatched and fee lines, and alert on any non-zero diff.
10. **Test matrix in sandbox.** Cover success, decline, 3DS/OTP challenge, abandoned checkout, duplicate webhook, out-of-order events, tampered signature, refund, and partial refund. Use the gateway test cards and methods, never real cards in live mode.
11. **Go live.** Swap to live keys via env vars, register the live webhook URL (its secret differs from test), make a small real transaction plus a refund, and watch the first day's reconciliation.

## Quality bar

- [ ] The amount is computed server-side from the DB, and client-sent amounts are ignored
- [ ] Every webhook or callback is signature-verified on the raw body with constant-time compare. Failures are rejected and logged
- [ ] Stripe timestamp tolerance is > 0 (5 minutes by default), and replays outside it are rejected
- [ ] The Razorpay payment signature uses the server-stored `order_id`
- [ ] ToyyibPay fulfilment happens only after the hash check **and** `getBillTransactions` shows success (status 1)
- [ ] The event-ID dedupe table has a unique constraint. Duplicate deliveries are a no-op
- [ ] Order fulfilment is a conditional update (pending → paid), so it runs exactly once
- [ ] Idempotency keys go on all create/refund POSTs (Stripe: ≤255 chars, kept ≥24 h). Keys contain no PII
- [ ] Money is stored as integer minor units with an ISO 4217 currency
- [ ] PCI: no PAN/CVV in logs, DB, analytics or error trackers. SAQ type is documented and confirmed with the acquirer (PCI DSS v4.0.1)
- [ ] For SAQ A with an embedded iframe, page script protection is evidenced (6.4.3 / 11.6.1 techniques, or written TPSP confirmation)
- [ ] TLS 1.2+ is used everywhere, and secrets live in env vars only (`STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`, `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`, `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET`, `PAYPAL_WEBHOOK_ID`, `TOYYIBPAY_USER_SECRET_KEY`)
- [ ] The daily reconciliation job runs and alerts on any mismatch
- [ ] Every row of the sandbox test matrix passes, with evidence saved

## Common mistakes

- **Fulfilling on the success redirect.** Users close tabs, and attackers open `/success?order=123` directly. Only a verified webhook or a server-side status fetch marks paid.
- **Signature fails, so verification gets disabled "temporarily".** The cause is almost always a body parser that re-serialised the JSON. Capture the raw bytes on that route, and exempt it from CSRF, not from verification.
- **Trusting the order ID the browser sends back.** On Razorpay this lets someone pair a cheap payment with an expensive order. Use your stored ID.
- **Trusting the ToyyibPay callback `status` field.** It's a plain POST. Check the hash, then confirm with `getBillTransactions`.
- **Double fulfilment on retries.** Gateways retry for days (Stripe up to 3 days in live mode, PayPal up to 25 times over 3 days). Use a dedupe table plus a conditional update.
- **Same webhook secret for test and live.** They differ, so live webhooks fail on launch day. Keep separate env vars per environment.
- **Floats for money.** `0.1 + 0.2` drifts in totals. Use integers in minor units.
- **Assuming event order.** `invoice.paid` can arrive before `invoice.created`, so design state transitions to tolerate it.
- **Logging full webhook payloads to a third-party log tool.** They may contain personal data. Redact or hash them.

## Verify before done

1. `python3 -I scripts/verify_webhook_sig.py selftest` shows 10/10 PASS, demonstrating the schemes and the tamper and replay cases.
2. Run the sandbox test matrix with evidence (screenshots or logs per row) for success, decline, 3DS/OTP, duplicate webhook (resend from the dashboard/CLI, and the order changes once only), tampered body (expect 400), refund and partial refund.
3. Run the reconciliation on sandbox data: zero diffs, or explained diffs.
4. Grep the codebase and logs for card-number patterns and secrets, and confirm none are found.
5. Run the go-live checklist: live keys and live webhook secret set, small live payment and refund done.

## Handover

- Sequence diagram (order → checkout → webhook → fulfil → reconcile)
- Env var list (names only) per environment + secret rotation steps per gateway
- Webhook endpoints, subscribed event types, and the dedupe table schema
- Test matrix with results, and the go-live checklist signed off
- Reconciliation job schedule, report sample and alert recipients
- PCI note: integration type → expected SAQ, plus the evidence list. Add: "confirm with your acquirer and a QSA if unsure"
- Refund SOP (who, limits, audit log)

## Examples

1. "Add Razorpay to my booking site so customers can pay by UPI and cards." The agent delivers server-side Orders API creation, Standard Checkout, payment-signature check with the stored order ID, a webhook with `x-razorpay-event-id` dedupe, refunds and a sandbox test matrix.
2. "Customers paid with Stripe but some orders still show pending." The agent diagnoses webhook delivery logs, raw-body signature failures and missing event types, adds a dedupe table and conditional fulfilment, and backfills via the API.
3. "We sell in Malaysia — set up ToyyibPay FPX for invoices." The agent delivers `createBill` with a cents amount and external reference, a callback hash check plus `getBillTransactions` confirmation, the sandbox at the dev host, and reconciliation.
4. "Which PCI SAQ do we need if we embed Stripe Elements on our checkout page?" The agent explains the SAQ A vs A-EP criteria for embedded vs merchant-controlled forms, lists the script-protection evidence needed, and recommends confirming with the acquirer.

## References

- `references/webhook-verification.md`: exact per-gateway verification steps, headers, retries and pitfalls. Read before writing any handler.
- `references/pci-scope.md`: SAQ A / A-EP / D decision guide under PCI DSS v4.0.1. Read when choosing the checkout style.
- `references/reconciliation-refunds.md`: refund rules, reconciliation report format and dispute handling.
- `references/sources.md`: official URLs.
