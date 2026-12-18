# India GST tax invoice: development checklist

**Checklist only, not advice.** Built from CGST Rules (rule 46) and GSTN/CBIC notices as summarised by public sources on 2026-12-18. Have a chartered accountant confirm before go-live; check the latest notifications.

## Tax invoice fields (CGST Rules, rule 46)
- [ ] Supplier name, address and GSTIN
- [ ] Invoice number: consecutive serial, **max 16 characters**, letters/digits and the special characters hyphen `-` and slash `/` only; unique for the financial year (one or more series allowed)
- [ ] Date of issue
- [ ] Recipient name, address and GSTIN/UIN if registered
- [ ] Unregistered recipient with taxable value of INR 50,000 or more: name, address, delivery address, and state name + state code (confirm current threshold)
- [ ] HSN code (goods) / SAC (services) — digits per turnover (below)
- [ ] Description of goods or services
- [ ] Quantity and unit (UQC) for goods
- [ ] Total value of supply
- [ ] Taxable value after discounts/abatement
- [ ] Tax rate split: CGST, SGST/UTGST, IGST, cess
- [ ] Tax amount for each of the above
- [ ] Place of supply with state name (for inter-state supplies)
- [ ] Delivery address if different from place of supply
- [ ] Whether tax is payable on reverse charge
- [ ] Signature or digital signature of the supplier/authorised representative (not required on e-invoices per proviso — confirm)
- [ ] Copies: goods in triplicate (recipient / transporter / supplier), services in duplicate (rule 48) — e-invoicing changes this; confirm

## HSN digits (Notification 78/2020-Central Tax, from 1 Apr 2021)
| Aggregate turnover in preceding FY | HSN/SAC digits |
|---|---|
| Up to INR 5 crore | 4 digits (mandatory for B2B; B2C optional — confirm) |
| Above INR 5 crore | 6 digits |
Store the full 8-digit code where known; print the digits required.

## Other documents
- Bill of supply (exempt supplies / composition dealers), credit note, debit note, receipt voucher, refund voucher, payment voucher, delivery challan — each has its own particulars (rules 49–55).
- Credit/debit notes must reference the original invoice number and date.

## E-invoicing (IRN)
- **Applicability:** registered persons whose aggregate turnover exceeded **INR 5 crore** in any financial year from 2017-18 onward (Notification 10/2023-CT, from 1 Aug 2023) for B2B, exports and certain other supplies. Exempt classes exist (e.g. SEZ units, insurers, banks/NBFCs, GTA, passenger transport, multiplex admissions — confirm list). Lower thresholds have been discussed; none notified as of mid-2026 per secondary sources.
- **Flow:** build JSON per the e-invoice schema (INV-01) → submit to an Invoice Registration Portal (IRP) directly or via a GSP/ASP → receive **IRN** (hash), acknowledgement number/date and a **signed QR code** → print QR on the invoice.
- **Time limit:** taxpayers with AATO **INR 10 crore or more** must report invoices to the IRP within **30 days** of the invoice date (from 1 Apr 2025, GSTN advisory); late invoices are rejected.
- **Cancellation:** IRN can be cancelled within 24 hours on the IRP (no partial cancel); after that use a credit note. Confirm current window.
- **B2C dynamic QR:** required for very large taxpayers (aggregate turnover above INR 500 crore, Notification 14/2020-CT) — confirm.
- **E-way bill** for movement of goods above the value threshold — can be generated with the IRN; confirm thresholds by state.

## Engine rules to get reviewed
- Place of supply decides IGST vs CGST+SGST — not simply the buyer's address.
- Reverse charge supplies, composition dealers, exports (with/without payment of IGST, LUT), SEZ supplies.
- Discount before vs after supply (affects taxable value).
- Rounding: tax computed per line and summed vs on totals — be consistent with the e-invoice payload.
- Records retention: generally 72 months from the due date of the annual return for the year (section 36).
