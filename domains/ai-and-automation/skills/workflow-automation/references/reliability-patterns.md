# Reliability patterns

## Idempotency keys
- **Derive the key from the business event, not from the run.**
  - Form: `response_id`
  - Order: `order_id + ":" + event_type`
  - Monthly invoice: `customer_id + ":" + YYYY-MM`
  - Email: `template + ":" + recipient_id + ":" + business_key`
- **Store keys where uniqueness is enforced:**
  - DB table with a UNIQUE index (best)
  - the tool's built-in key-value or table storage (e.g. a Make Data store) keyed by the key
  - a sheet column checked with a lookup (weakest, because of race conditions)
- **Order of operations:**
  1. Reserve the key (`status=processing`).
  2. Perform the side effect, passing the API's idempotency key if it has one.
  3. Mark `done` with the external ID.
  4. On a crash between steps 1 and 3, the replay sees `processing` older than N minutes, *checks the external system* for the object, then completes or retries.
- **Never use timestamps or random IDs per run as keys.** They make every retry look new.

## Retry policy

| Error | Retry? | How |
|---|---|---|
| Network timeout, connection reset | Yes | Backoff: 1 s, 2 s, 4 s, 8 s … with jitter, max ~5 tries, then alert |
| HTTP 429 | Yes | Wait `Retry-After` (seconds or HTTP date) if present, else backoff |
| HTTP 500/502/503/504 | Yes | Backoff. Alert if it persists |
| HTTP 400/422 validation | No | Route to a human queue with the payload |
| HTTP 401/403 | No | Alert immediately: credential expired or revoked |
| HTTP 404 on update | No | Investigate: record deleted, or wrong environment |

A timeout on a create call is *unknown outcome*, not failure. Check before retrying unless the API supports idempotency keys.

## Rate limits
- Look up the published limits per API and per plan. Throttle to about 70–80% of the limit.
- Batch writes: one append of 100 rows beats 100 single appends.
- Stagger scheduled flows away from :00, and spread large backfills over time windows.
- For webhooks fan-in bursts, enqueue first, then process with bounded concurrency.

## Dedupe for polling triggers
- Keep a cursor (`last_seen_id` or `updated_at` + id tiebreaker). Process strictly greater values.
- On sheets, add hidden columns `automation_status` and `automation_key`, and only pick rows where status is empty. Write the status back immediately.

## Replay procedure
1. Find failed runs in the run log (status = failed) or the tool's history.
2. Fix the cause (credential, data, mapping).
3. Re-run from the failed step with the same idempotency key, so already-done side effects are skipped.
4. Record the replay in the log (`retry_of`).

## Time
- Store UTC (ISO 8601 with `Z`). Convert to the business timezone (IANA name, e.g. `Asia/Kolkata`, `Asia/Kuala_Lumpur`) only for display and scheduling.
- Schedule "9:00 local" with the tool's timezone setting, not a UTC offset, so DST is handled.

## Email specifics
- Send from an authenticated domain (SPF, DKIM, DMARC aligned) or messages land in spam.
- Use transactional email providers for volume. Respect unsubscribe for anything promotional.
- Attachments such as invoices: generate, store, then email a link or attachment, and keep the stored copy as the record.
