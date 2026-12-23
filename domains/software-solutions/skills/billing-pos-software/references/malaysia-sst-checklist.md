# Malaysia SST invoice and e-Invoice: development checklist

**Checklist only, not advice.** Built from public RMCD/LHDN-derived sources on 2026-12-18. The e-Invoice timeline has changed several times; confirm the current position on the official LHDN (hasil.gov.my) timeline page and with a licensed tax agent before go-live.

## SST basics to model
- Sales tax (on taxable goods manufactured/imported) and service tax (on prescribed taxable services) are separate taxes under the Sales Tax Act 2018 and Service Tax Act 2018, administered by the Royal Malaysian Customs Department (RMCD).
- Rates differ by item/service category and have changed (service tax scope and rates were revised in 2024 and the scope expanded in July 2025). **Keep rates and taxable categories as effective-dated data; check current rates.**
- Only SST-registered persons may charge SST on an invoice.

## SST invoice particulars (service tax; sales tax similar — confirm)
- [ ] Invoice serial number
- [ ] Date of issue
- [ ] Name, address and SST registration number of the registered person
- [ ] Name and address of the customer
- [ ] Description of the goods/services
- [ ] Quantity and amount per item/service
- [ ] Total amount excluding tax
- [ ] Rate and amount of tax per item (and per rate where mixed)
- [ ] Total amount payable including tax
- [ ] Invoice in Bahasa Malaysia or English
- [ ] Credit/debit notes reference the original invoice; never edit the original
- [ ] Retain invoices, credit/debit notes and cancelled invoices for 7 years

## e-Invoice (LHDN / MyInvois)
- **Model:** Continuous Transaction Control — each e-Invoice is submitted to IRBM's MyInvois (portal or API) for near-real-time validation; validated documents get a **UUID** and a **QR code/validation link** to show on the visual invoice. Peppol is an alternative channel via service providers.
- **Data:** about 55 data fields per the IRBM e-Invoice Guideline and Specific Guideline (supplier/buyer TIN and registration/ID, SST registration number where applicable, MSIC code, classification code, tax type and amount, etc.). Format: UBL 2.1 in XML or JSON with a digital signature.
- **Documents:** invoice, credit note, debit note, refund note, and self-billed variants.
- **B2C:** where buyers don't ask for an e-Invoice, a **consolidated e-Invoice** of the month's receipts is submitted within the allowed days after month end (confirm days; some activities are excluded from consolidation).
- **Cancel/reject window:** 72 hours after validation (supplier cancels or buyer rejects); after that, use credit/debit notes.
- **Phases (LHDN timeline, checked 2026-12-23):**
  - Phase 1: turnover/revenue above MYR 100 million — from 1 Aug 2024
  - Phase 2: above MYR 25 million to 100 million — from 1 Jan 2025
  - Phase 3: above MYR 5 million to 25 million — from 1 Jul 2025
  - Phase 4: up to MYR 5 million — from 1 Jan 2026
  - Exempt: below **MYR 3 million**. The threshold was raised more than once (news reports: from MYR 1 million to 3 million, effective 1 Sep 2026; penalty-free relaxation periods announced). **Re-check the official timeline before deciding a client is in or out of scope.**
  - Reported: even exempt businesses may need an individual e-Invoice for single transactions above a value limit — confirm.
- **Sandbox:** MyInvois has a pre-production environment; get client ID/secret (`MYINVOIS_CLIENT_ID`, `MYINVOIS_CLIENT_SECRET`) and a digital certificate before development.

## Engine rules to get reviewed
- Which items/services are taxable vs exempt; group relief and B2B exemptions for services.
- Imported services and digital service tax for foreign providers.
- Rounding to the nearest 5 sen for cash payments (if adopted) shown separately from tax.
