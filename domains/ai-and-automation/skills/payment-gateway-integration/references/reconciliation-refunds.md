# Refunds, reconciliation and disputes

## Refund rules
- Refunds start only from the server, by a permitted role, with an idempotency key (Stripe `Idempotency-Key`; for other gateways, your own `refund_request_id` stored with a UNIQUE constraint before you call the API).
- Use a `refunds` table: `id, payment_id, amount_minor, reason, requested_by, gateway_refund_id UNIQUE, status (pending|succeeded|failed), created_at`.
- Constraint: `SUM(refunds.amount_minor WHERE status != 'failed') <= payments.amount_minor`. Enforce it in a transaction with a row lock on the payment.
- Mark refunds final from the refund webhook or a status fetch, not from the API call response alone.
- Reverse fulfilment (stock, access, booking) in the same business transaction, and write an audit log entry.
- Not every gateway or method supports partial or instant refunds. Check the current gateway docs per method (UPI, FPX, wallets).

## Daily reconciliation job
Inputs:
- the gateway's settlement, payout or balance-transaction export via API for D-1
- your `payments` and `refunds` for D-1

Match on the gateway payment or refund ID. Output a CSV and a summary:

| Bucket | Meaning | Action |
|---|---|---|
| matched | ID and amount equal | none |
| missing_in_db | gateway has it, you don't | webhook missed: replay or fetch, then investigate |
| missing_in_gateway | you show paid, gateway doesn't | **stop fulfilment**, investigate as possible fraud or bug |
| amount_mismatch | same ID, different amount | investigate currency or partial capture |
| fees / adjustments | gateway fees, reserves, chargebacks | post to accounting |

Alert on any non-zero count in the last three buckets. Keep reports for the client's accounting retention period, as the accountant advises.

## Disputes and chargebacks
- Subscribe to the dispute events (Stripe `charge.dispute.*`, and the PayPal and Razorpay equivalents per their docs).
- On a dispute: freeze further fulfilment for that customer if policy says so, and gather evidence (order, delivery proof, communication, ToS acceptance).
- Respond in the gateway dashboard before its deadline.
- Track the dispute rate monthly. High rates put the merchant account at risk.

## Go-live checklist
- [ ] Live keys in production env vars only. Test keys absent from production
- [ ] Live webhook endpoint registered, with event types limited to those used, and live signing secret set
- [ ] One small live payment + refund done and reconciled
- [ ] Alert recipients confirmed
- [ ] Dashboard users have MFA, and leavers removed
