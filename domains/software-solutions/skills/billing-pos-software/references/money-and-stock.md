# Money, numbering, stock and offline sync

## Money
- Types: Postgres `NUMERIC(18,2)` (amounts), `NUMERIC(18,4)` (unit prices if fractional), `NUMERIC(7,4)` (rates); or integer minor units (`amount_paise`, `amount_sen`). JS: `decimal.js`/`big.js` or integers; Python: `decimal.Decimal`; Java: `BigDecimal`. JSON: strings.
- One `round_money()` function used by screen, PDF, API and e-invoice payload.
- Rounding rule options — pick one per jurisdiction, document it, test it:
  - Tax per line, rounded per line, totals = sum of rounded lines (most predictable for e-invoicing).
  - Tax on invoice total per rate (smaller rounding drift; must still match line display).
- Cash rounding (nearest 1 rupee / 5 sen etc.) as a separate `round_off` line, never hidden in item prices.
- Discounts: store type (percent/amount), level (line/invoice), and whether before tax; allocate invoice-level discounts to lines pro rata (largest-remainder method so cents add up).

## Numbering
```sql
-- one row per (company, series, fiscal_year)
UPDATE doc_series SET next_no = next_no + 1
 WHERE id = $1 RETURNING next_no - 1 AS allocated;   -- in the same transaction as the INSERT of the posted invoice
```
- Draft documents have no number; the number is assigned at posting.
- Offline devices: own series per device or pre-allocated blocks; never generate the final number on two devices from one counter.

## Stock ledger
```
stock_movements(id, sku_id, location_id, qty_delta, unit_cost, reason, ref_type, ref_id, batch, expiry, at, user_id)
```
- Reasons: `purchase_receipt`, `sale`, `sale_return`, `transfer_out/in`, `adjustment` (reason code required), `stocktake`.
- Valuation: FIFO or weighted average — match the accounting policy; don't switch mid-year.
- Nightly check: cached on-hand vs `SUM(qty_delta)`; alert on any mismatch.
- Stocktake: freeze or snapshot, count, post the difference as one adjustment per SKU with approval.

## Offline-first POS
- Local store: IndexedDB (web/PWA) or SQLite (native). Product/price cache with version.
- Each sale: `client_uuid`, device id, local time + server time on sync, local number from device series.
- Sync endpoint is idempotent (`INSERT … ON CONFLICT (client_uuid) DO NOTHING`), returns server ids.
- Conflicts: price changed while offline → honour the price at sale time, flag; stock negative → accept sale, flag for review.
- Sync order: master data down, sales up, then e-invoice queue.
- Show sync status on screen; block day-close until synced.

## Payments
- Card: integrated terminal or hosted gateway (card data never stored). UPI / DuitNow: dynamic QR with amount + reference, confirm by webhook/callback, not by cashier tap.
- Split tenders; refunds to original tender by default; cash drawer opens only on cash tenders.
- Day close: expected cash = opening float + cash sales − cash refunds − payouts; record counted and variance.

## Security
- Roles: cashier, supervisor (voids, discounts above limit), manager (prices, stock adjustments), admin.
- Supervisor PIN override logged with both users.
- Backups: daily encrypted off-site + point-in-time recovery; restore test monthly.
