---
name: billing-pos-software
description: Designs and builds billing, invoicing and point-of-sale (POS) software with inventory/stock, receipts, payments, returns, offline-first sales, exact decimal money and an audit trail. Includes India GST tax-invoice fields and e-invoicing (IRN/QR) and Malaysia SST invoice fields and MyInvois e-Invoice as development checklists, always to be confirmed with a qualified accountant. Use it when the user asks for "billing software", "POS system", "invoice generator", "GST billing app", "SST invoice", "e-invoice integration", "inventory and stock management" or "shop/restaurant billing".
license: MIT
metadata:
  author: Fruit Labs
  domain: software-solutions
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Billing, invoicing and POS software

You get a billing/POS system whose numbers always add up: decimal money, documented rounding, immutable posted documents, gap-free numbering per series, stock that reconciles to movements, and invoices that carry the fields the target tax regime expects. The bar: an auditor can trace every rupee/ringgit from receipt to ledger, and a till that loses internet keeps selling without duplicates.

> **Not tax or legal advice.** Tax fields and thresholds below are a development checklist from public sources (checked 2026-12-18). Rules change by notification. Before go-live, have a qualified chartered accountant / tax adviser for the jurisdiction confirm invoice formats, rates, thresholds and e-invoicing obligations.

## Intake

1. **Business type and channels:** retail counter, restaurant (tables/KOT), service invoicing, wholesale B2B, e-commerce? Default: retail counter + B2B invoices.
2. **Jurisdiction(s):** India GST, Malaysia SST, other? Default: ask; never guess tax.
3. **E-invoicing obligation:** does the business fall under India IRN/QR or Malaysia MyInvois rules? Default: design for it (it's cheap to add early), switch on when the accountant confirms.
4. **Devices and connectivity:** web, Android tablet, desktop; receipt printer (ESC/POS 58/80 mm), barcode scanner, cash drawer; internet reliability? Default: PWA/web + offline mode, 80 mm thermal printer.
5. **Stock model:** single store or multi-location, batches/expiry, serial numbers, variants? Default: multi-location ready, FIFO valuation, batches optional.
6. **Integrations:** payment terminal/UPI/DuitNow QR, accounting software export, e-commerce sync? Default: dynamic payment QR + CSV/accounting export.
7. **Build or adapt:** custom build vs extend an open-source ERP/POS (e.g. ERPNext/Odoo-class)? Default: custom only if workflows are unusual; otherwise adapt.

## Output levels

- **quick:** data model + invoice template + `invoice_check.py`-clean sample invoices.
- **standard (default):** working app: products, customers, invoices, credit notes, POS screen, payments, stock movements, receipts, reports (sales, tax summary, stock), roles, backups.
- **detailed:** standard + offline-first POS sync, multi-location transfers, purchase orders/GRN, e-invoice integration in sandbox, accounting export, audit log viewer, automated tests on all money paths.
- **expert:** detailed + multi-tenant SaaS, high-volume (many tills) sync with conflict handling, production e-invoicing with retries/queues, fiscal-period close, data warehouse, penetration test.
- **Audience:** `beginner` = cashier/owner guide; `pro` = schema, APIs, runbooks; `client-ready` = demo data, accountant review pack.

## Workflow

1. **Money rules first** (`references/money-and-stock.md`): store amounts as integer minor units or `DECIMAL(18,2)`/`NUMERIC`; never floats. Rates as `DECIMAL(7,4)`. Decide and document rounding: per line vs per invoice tax, `ROUND_HALF_UP`, cash rounding to the nearest legal unit shown as a separate "round off" line.
2. **Document model:** `quotation → order → invoice → payment`, plus `credit_note` / `debit_note` referencing the original. A **posted invoice is immutable**; corrections only by credit/debit note. Cancelled invoices keep their number with status `cancelled`.
3. **Numbering:** one sequence per series (per FY, per branch, per document type), allocated in the same DB transaction that posts the document (`SELECT … FOR UPDATE` on a counter row, or a gap-free sequence table — not a DB auto-increment, which leaves gaps on rollback). Offline tills get their own prefix (`T01-`) so numbers never collide.
4. **Tax engine:** tax determined by item tax category + seller/buyer location + date (rates are effective-dated rows, never constants in code).
   - India: intra-state → CGST + SGST/UTGST; inter-state → IGST, decided by place of supply. HSN/SAC on lines. See `references/india-gst-checklist.md`.
   - Malaysia: sales tax (goods) and service tax (services) with item-level rates and exemptions; e-Invoice via MyInvois. See `references/malaysia-sst-checklist.md`.
5. **Stock:** every change is a row in `stock_movements` (receipt, sale, return, transfer, adjustment with reason, stocktake). On-hand = sum of movements (cache it, rebuild nightly to verify). Negative stock: block or allow-and-flag (decide with the client).
6. **POS screen:** barcode-first, keyboard-first, < 100 ms per scan; hold/resume bill; split payments; returns against original receipt; day open/close with cash count (expected vs counted variance); shift reports.
7. **Offline-first:** local DB (IndexedDB/SQLite) queue; each sale has a client-generated UUID; server upsert is idempotent on that UUID; stock conflicts resolved server-side and flagged, never silently dropped. E-invoice submission queued and retried when online, within the legal time limit.
8. **Receipts/invoices:** HTML/PDF templates with all checklist fields; thermal receipt via ESC/POS (raw) or the OS print dialog; QR code where required. Test on a real 58/80 mm printer — width and fonts differ.
9. **Audit trail:** append-only `audit_log(who, when, what, before, after, device)` for price changes, discounts above limit, voids, returns, stock adjustments, user/role changes. Retain for the statutory period (India: generally 72 months from the due date of the annual return; Malaysia: 7 years — confirm).
10. **E-invoicing integration** (when applicable): build the payload from the posted invoice, sign/submit via the official API or a licensed intermediary (GSP/IRP in India; MyInvois API or a Peppol service provider in Malaysia), store the returned IRN/UUID, QR and validation status on the invoice, and print them.
11. **Check:** run `python3 scripts/invoice_check.py <invoice.json> --profile in-gst|my-sst` on generated invoices in CI; it validates required fields, arithmetic and rounding.

## Quality bar

- [ ] No float types anywhere in money paths (schema, code, API JSON uses strings or integers).
- [ ] Every posted document immutable; corrections via credit/debit notes referencing the original.
- [ ] Invoice numbers unique and consecutive per series; no gaps except documented cancelled numbers.
- [ ] India: tax invoice contains every rule 46 field in `references/india-gst-checklist.md`; HSN digits match turnover; IRN + signed QR printed when e-invoicing applies.
- [ ] Malaysia: SST invoice particulars present (registration number, tax rate and amount per line); e-Invoice validated with MyInvois UUID/QR when in scope.
- [ ] Tax rates effective-dated in data; changing a rate needs no code change.
- [ ] Stock on-hand equals the sum of movements for every SKU/location (nightly check passes).
- [ ] Offline sale replay is idempotent (same UUID twice → one invoice).
- [ ] Audit log covers voids, discounts, price edits, stock adjustments, role changes.
- [ ] Roles enforce separation: cashier can't edit prices or delete invoices.
- [ ] Card data never touches your servers (terminal/hosted gateway; PCI DSS scope minimal).
- [ ] Accountant sign-off recorded before go-live.

## Common mistakes

- **Floats for money.** `0.1 + 0.2` errors become tax mismatches with the e-invoice portal. Fix: Decimal/integers end to end, including JSON.
- **Rounding per invoice in one place and per line in another** (screen vs PDF vs e-invoice). Totals differ by 0.01 and the portal rejects them. Fix: one rounding function, one documented rule.
- **Editing a posted invoice "just to fix a typo".** Breaks audit and e-invoice sync. Fix: cancel (within the allowed window) or credit note.
- **Hard-coded tax rates.** Rates change by notification and the next update ships wrong bills. Fix: effective-dated rate table.
- **Auto-increment for invoice numbers.** Rollbacks leave gaps; offline tills collide. Fix: series counter in the posting transaction; per-device prefixes.
- **Stock as a single editable number.** Nobody can explain variances. Fix: movements ledger.
- **IGST vs CGST+SGST decided by the buyer's billing address** instead of place of supply. Fix: implement place-of-supply rules and get them reviewed.
- **Treating e-invoice submission as fire-and-forget.** Failures surface weeks later. Fix: status column, retry queue, daily exception report.
- **Thermal receipt designed in a browser at A4** — cut-off columns. Fix: design at 32/48 characters per line and print-test.

## Verify before done

1. `python3 scripts/invoice_check.py` on at least: one B2B, one B2C, one credit note, one multi-rate invoice → 0 errors; show output.
2. Automated tests: rounding edge cases (x.xx5, many small lines), rate change on a date boundary, return of a discounted item, split payment.
3. Offline test: disconnect, make 20 sales, reconnect twice → exactly 20 invoices, numbers in series, stock correct.
4. Stock reconciliation query returns 0 mismatches after the test day.
5. Print a real receipt and an A4/PDF invoice; photograph/attach; tick every checklist field.
6. E-invoice sandbox: submit, receive IRN/UUID + QR, cancel within window; show responses.
7. Walk the accountant through sample documents; record approval.

## Handover

- App + source, schema diagram, `.env.example` (names like `IRP_CLIENT_SECRET`, `MYINVOIS_CLIENT_SECRET` only).
- Invoice/receipt templates and sample PDFs; tax checklist with accountant sign-off.
- Cashier guide, owner guide (reports, day close), admin guide (rates, users, series).
- Backup/restore runbook; e-invoice failure runbook.
- Test evidence from "Verify before done".

## Examples

1. "Make GST billing software for my hardware shop with barcode scanning and stock." → POS with barcode flow, CGST/SGST/IGST engine, HSN on items, thermal receipts, A4 tax invoices, stock ledger, GSTR-ready sales export; accountant review step.
2. "We're in Malaysia — our invoicing system needs SST and LHDN e-Invoice." → SST particulars on invoices, MyInvois API integration in sandbox (or via a provider), consolidated B2C flow, status tracking, checklist for adviser confirmation.
3. "Restaurant POS that works when the internet drops." → offline-first PWA, table/KOT flow, per-device numbering, idempotent sync, day-close cash count, kitchen printer routing.
4. "Our invoice totals don't match the e-invoice portal by a few paise." → rounding audit, single rounding function, regression tests with `invoice_check.py`.

## References

- `references/money-and-stock.md` — decimal handling, rounding, numbering, stock ledger, offline sync; read before schema design.
- `references/india-gst-checklist.md` — rule 46 fields, HSN digits, e-invoicing IRN/QR thresholds and time limits.
- `references/malaysia-sst-checklist.md` — SST invoice particulars, MyInvois phases/thresholds as last reported.
- `scripts/invoice_check.py` — read-only field and arithmetic checker; `examples/` has a passing and a failing sample.
- `references/sources.md` — URLs; re-check before go-live.
