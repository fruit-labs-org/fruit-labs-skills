# Sources (checked 2026-12-18)

- HMRC VAT Notice 700, section 16 "VAT invoices": the fields a full VAT invoice must show, normally issued within 30 days of the tax point, and the less-detailed invoice threshold. https://www.gov.uk/guidance/vat-guide-notice-700
- GOV.UK, VAT record keeping: invoices must show the VAT number, with VAT shown separately. https://www.gov.uk/vat-record-keeping/vat-invoices
- GOV.UK, late commercial payments: the default due date is 30 days if none is agreed, and agreed terms are usually up to 60 days for business deals. https://www.gov.uk/late-commercial-payments-interest-debt-recovery
- GOV.UK, charging interest on commercial debt: statutory interest is 8% plus the Bank of England base rate for B2B, unless the contract sets a rate. https://www.gov.uk/late-commercial-payments-interest-debt-recovery/charging-interest-commercial-debt
- Python `decimal` module (used for money rounding): https://docs.python.org/3/library/decimal.html

Not verified here, so check locally: GST tax-invoice rules for each country, EU VAT invoice rules, and US state sales tax on services. The checklist is deliberately generic for this reason.

The proven practice (review gates, rounds, the bug-fix window, source files after payment) comes from anonymised real client work by the authors.
