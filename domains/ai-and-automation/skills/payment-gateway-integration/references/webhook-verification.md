# Webhook and callback verification per gateway (checked 2026-12-18)

The universal rules:
- Read the **raw request bytes** and verify before parsing.
- Compare in constant time (`hmac.compare_digest`, `crypto.timingSafeEqual`).
- Reject with 4xx on failure.
- Dedupe by event ID.
- Return 2xx fast and process async.

## Stripe
- **Header:** `Stripe-Signature: t=<unix>,v1=<hex>[,v1=<hex>...][,v0=...][,secret=...,destination=...,payload=...]`
- **Algorithm:** HMAC-SHA256, key = endpoint signing secret (`whsec_...`), message = `t + "." + raw_body`.
- **Rules:**
  - Accept if **any** `v1` matches, since several appear during secret rolling (the old secret can be kept for up to 7 days).
  - Ignore `v0`, which is fake and sandbox only, and ignore all debug entries (`secret`, `destination`, `payload`). They aren't signed, and their order and number aren't fixed.
  - Libraries use a default tolerance of 5 minutes. Never set tolerance to 0, which disables the replay check. Keep server time in sync (NTP).
  - Each retry carries a new timestamp and signature.
- **Delivery:**
  - Live mode retries with exponential backoff for up to 3 days. Sandbox retries 3 times over a few hours.
  - Order isn't guaranteed and duplicates happen. Dedupe on `event.id`; for the rare case of two Event objects, use `data.object.id` + `event.type`.
- **Other:**
  - Redirects (3xx) count as failures.
  - TLS 1.2/1.3 only.
  - Stripe also publishes webhook IP ranges for allow-listing, in addition to the signature check.
- **Local testing:** `stripe listen --forward-to localhost:4242/webhook` prints a signing secret; `stripe trigger payment_intent.succeeded` sends a test event.
- **Idempotency:**
  - `Idempotency-Key` header on POST (≤255 chars; v1 keys are pruned after ≥24 h).
  - Same key + different params gives an error. The v1 API replays the first result, including 500s.
  - Don't put PII in keys.

## Razorpay
- **Webhook:** header `X-Razorpay-Signature` = HMAC-SHA256(raw body, key = webhook secret set in the Dashboard). "Do not parse or cast the webhook request body."
- **Dedupe:** use the `x-razorpay-event-id` header, which is unique per event.
- **Secret rotation:** retries of older events were signed with the old secret, so keep it until they drain.
- **Payment signature (Checkout handler):**
  - `expected = HMAC_SHA256(order_id + "|" + razorpay_payment_id, key = key_secret)`, where `order_id` is the one **your server created and stored**, not the one Checkout returned. Compare with `razorpay_signature`.
  - On mismatch, reject: don't fulfil, don't retry.
- **Orders:**
  - Create via the server-side Orders API with the amount in the currency subunit.
  - Payments without an `order_id` can't be captured and are auto-refunded.
  - Uncaptured payments auto-refund after a fixed time, so enable auto-capture or capture explicitly.
- **Testing:**
  - Test-mode events have the same payload shape as live.
  - Localhost can't receive webhooks, and some tunnelling domains are blocked by Razorpay, so use a real HTTPS staging URL.
- **Ordering:** events can arrive out of order.

## PayPal (REST)
- **Headers:** `paypal-transmission-id`, `paypal-transmission-time`, `paypal-cert-url`, `paypal-auth-algo`, `paypal-transmission-sig`.
- **Option A, postback (simplest and safest):**
  - `POST /v1/notifications/verify-webhook-signature` with required fields `auth_algo`, `cert_url`, `transmission_id`, `transmission_sig`, `transmission_time`, `webhook_id` (from your app config, env `PAYPAL_WEBHOOK_ID`) and `webhook_event`.
  - Post `webhook_event` back *exactly as received*.
  - Accept only `verification_status == "SUCCESS"` (the enum is SUCCESS/FAILURE).
  - Mock or simulator events can't be verified by postback.
- **Option B, self-verification:**
  - Build `transmissionId|timeStamp|webhookId|crc32(raw_body)`.
  - Verify `paypal-transmission-sig` (SHA256withRSA) with the certificate fetched from `paypal-cert-url`.
  - **Validate that the cert URL is on a PayPal domain before fetching it**, then cache the cert.
- **Delivery:** retries up to 25 times over 3 days on non-2xx responses, to HTTPS port 443.
- **Capture:** capture orders server-side and treat `PAYMENT.CAPTURE.COMPLETED` as the paid signal.

## ToyyibPay (Malaysia)
- **createBill:** `POST https://toyyibpay.com/index.php/api/createBill`. Key params: `userSecretKey`, `categoryCode`, `billAmount` (in cents), `billReturnUrl`, `billCallbackUrl`, `billExternalReferenceNo` (your order ID, keep it unique). The endpoint returns HTTP 200 even on failure, so check the body for a `BillCode`.
- **Callback POST fields:** `refno`, `status` (1 success, 2 pending, 3 fail), `reason`, `billcode`, `order_id`, `amount`, `transaction_time`, `hash`.
- **Hash:** `MD5(userSecretKey + status + order_id + refno + "ok")`. Compare to `hash`, and reject on mismatch. DuitNow QR callbacks use the same scheme but have no `transaction_time`.
- **Confirm before fulfilling:**
  - Call `POST .../api/getBillTransactions` with `billCode` (and `userSecretKey` for full details).
  - Find the transaction with matching `refno` and status success, and check that the amount equals your order amount.
  - MD5 is weak, so the server-side status check is the real proof.
- **Return URL:** the `billReturnUrl` query string is display only. Never fulfil from it.
- **Sandbox:** use `dev.toyyibpay.com` with sandbox credentials.

## Handler skeleton (any gateway)
```
POST /webhooks/<gateway>
  raw = request.raw_body()
  if not verify(raw, headers, secret): return 400
  event_id = extract_id(headers, raw)
  try INSERT webhook_events(gateway, event_id, payload_hash) ; on unique violation -> return 200
  enqueue(event_id) ; return 200
worker(event_id):
  obj = fetch_current_object_from_gateway_api()     # trust the API, not the payload, for money
  BEGIN; UPDATE orders SET status='paid' WHERE id=? AND status='pending'; if rowcount==1: fulfil(); COMMIT
  mark processed_at
```
