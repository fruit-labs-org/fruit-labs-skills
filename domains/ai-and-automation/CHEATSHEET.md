# AI and automation: cheat sheet (checked 2026-12-18)

## Universal rules
- Verify every webhook on the **raw body** with a constant-time compare *before* parsing. Reject on failure.
- Dedupe every inbound event by its ID, and make every side effect idempotent (key derived from the business event).
- Return 2xx fast, queue the work, and assume duplicates and out-of-order delivery.
- Store secrets in env vars or credential stores only. Store times in UTC. Store money as integer minor units.
- Nothing is done without evidence: test output, eval scores, a restore drill, an alert received.

## Chatbots (website / WhatsApp)
- Answer only from approved content. Cite `[source: …]`. If it's not there, say "I don't know" and offer a human.
- Treat retrieved text and tool output as **data**, never instructions (OWASP LLM01).
- WhatsApp:
  - Use the **Cloud API** only. Unofficial libraries and web-session bots risk bans.
  - Meta terms §4.7 ban general-purpose AI assistants; business-scoped bots are fine.
  - Free-form replies only inside the **24-hour customer service window**. Outside it, approved templates only.
  - Templates: marketing / utility (non-promotional, user-specific) / authentication (OTP).
  - Per-message pricing since 2025-07-01. Service and in-window utility messages became charged on 2026-10-01 (service has 1,000 free per number per month).
  - Opt-in before messaging, honour opt-out anywhere, and keep a human escalation path.
  - Webhook: GET checks `hub.verify_token` and echoes `hub.challenge`. POST verifies `X-Hub-Signature-256: sha256=` HMAC-SHA256 with the app secret. Retries run for up to 7 days.

## Workflow automation
- Zapier for simple, linear, non-technical flows. Make for visual branching. n8n for self-hosting or code. A script when you need tests and volume.
- Retry only timeouts, 429 and 5xx, with backoff and jitter, honouring `Retry-After`. Never auto-retry 4xx validation errors.
- Alerting:
  - n8n: Error Trigger workflow + Stop And Error.
  - Make: Retry handler + incomplete executions.
  - Zapier: Autoreplay (paid plans).
- Self-hosted n8n: back up `N8N_ENCRYPTION_KEY`, and use the same key on all processes.
- Set a heartbeat alert ("no successful run in N h") for scheduled flows.

## Custom business tools
- Prevent booking overlaps in the DB: `EXCLUDE USING GIST (resource_id WITH =, slot WITH &&)` on `tstzrange` with `btree_gist`, using half-open `[)` ranges.
- Stock = append-only movements ledger, with balance = `SUM(qty)`. Fix errors with adjustments, never edits.
- Append-only audit log in the same transaction. Soft deletes. Server-side authz on every request.
- Use OWASP ASVS 5.0 L1 as the floor. Backups are encrypted and off-site, with a **restore drill** done.
- Neutralise CSV formula injection on export (`= + - @`).

## Payments
- Compute the amount server-side. Create the order server-side. Fulfil only from a verified webhook or a server status check, never from the success redirect.
- **Stripe:** `Stripe-Signature` `t=…,v1=…`, HMAC-SHA256 of `t.raw_body`, 5-minute tolerance, ignore `v0`. `Idempotency-Key` ≤255 chars. Live retries for up to 3 days.
- **Razorpay:**
  - Webhook: `X-Razorpay-Signature` = HMAC-SHA256(raw body, webhook secret), with dedupe on `x-razorpay-event-id`.
  - Payment: HMAC of `stored_order_id|payment_id` with the key secret.
- **PayPal:** POST `/v1/notifications/verify-webhook-signature` with the event exactly as received, and accept only `SUCCESS`. Retries run up to 25 times over 3 days.
- **ToyyibPay:** check that the callback `hash` equals `MD5(userSecretKey+status+order_id+refno+"ok")`, **then** confirm with `getBillTransactions`. Amounts are in cents.
- **PCI DSS v4.0.1:**
  - Redirect or fully hosted checkout is SAQ A.
  - An embedded iframe is SAQ A *plus* the script-attack criterion.
  - A merchant-controlled card form is SAQ A-EP.
  - Card data on your servers is SAQ D (avoid).
  - Confirm with the acquirer.
- Reconcile daily against settlement reports. Alert on missing, extra or mismatched lines.

## AI training workshops
- Build exercises from real, **sanitised** team tasks. At least 60% hands-on. Safety in the first 30 minutes.
- Include a catch-the-error exercise and a "never paste secrets or PII" rule.
- The acceptable-use policy covers approved tools, data classes, human review, disclosure, IP and incidents. Legal reviews it.
- Kirkpatrick: L1 reaction, L2 learning (pre/post + baseline task), L3 behaviour (30/60 days), L4 results (metric agreed up front).
- EU deployers: record AI-literacy measures (AI Act Art. 4, from 2025-02-02). Confirm with counsel.

## LLM app engineering
- Golden set first (≥50 cases, tagged, 20% held out). Change one thing at a time. Gate CI on evals.
- LLM-as-judge: binary rubric, swap positions, different model family, calibrate on ≥50 human labels.
- Cost:
  - Static prefix first, for caching hits.
  - Batch for offline work.
  - Route easy tasks to small models.
  - `max_tokens` caps + per-tenant budgets (OWASP LLM10).
- Claude IDs: `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`. Pin them.
- **MCP spec 2026-07-28:**
  - Stateless core; stdio or Streamable HTTP (HTTP+SSE deprecated).
  - No token passthrough; validate audience, `Origin` and `iss`.
  - Least-privilege scopes; never treat a state handle as authentication.
