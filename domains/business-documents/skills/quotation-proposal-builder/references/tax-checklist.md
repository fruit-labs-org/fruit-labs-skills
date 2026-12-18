# Tax checklist for quotes (GST / VAT / sales tax)

This is structure only. Tax rules depend on the country, the registration status, the type of service and where the client is. **Confirm every item with an accountant before you put a rate on a quote.** Until then, show "Tax: as applicable" and a total that excludes tax.

## Questions for the user or their accountant
- [ ] Is the seller registered for GST, VAT or sales tax? Which registration number goes on documents?
- [ ] Which rate applies to this service? Do different line items have different rates?
- [ ] Where is the client: same state or region, another state, or another country? Cross-border services often change the treatment (for example zero-rating, reverse charge, export of services, or a different tax split).
- [ ] Is the client a business (with a tax ID) or a consumer? Some rules depend on this.
- [ ] Is a discount applied before tax? The usual practice is to tax the discounted amount. Confirm it.
- [ ] Do prices need to be shown tax-inclusive (common for consumers in some places) or tax-exclusive (common B2B)?
- [ ] Does a withholding tax or tax deducted at source apply to the client's payment?
- [ ] Is a quote enough, or does the client need a pro-forma invoice for the advance?

## Fields to have ready (they appear on the invoice, and some clients want them on the quote)
- [ ] The seller's legal name, address and tax registration number
- [ ] The client's legal name, address and tax ID if they're a business
- [ ] Document number (unique, sequential) and date
- [ ] Description, quantity, unit price and amount for each line
- [ ] Tax rate and tax amount for each rate, shown separately
- [ ] Total excluding tax, total tax, total including tax
- [ ] Place of supply or client location, where the local rules need it
- [ ] Any reverse-charge or exemption wording the accountant specifies

## A known reference example (UK, for structure only)
HMRC's VAT Notice 700, section 16, lists what a full VAT invoice must show. It includes a unique sequential number, the time of supply, the supplier's name, address and VAT number, the customer's name and address, a description, the quantity, rate and amount excluding VAT, the totals, and the total VAT. It also says invoices are normally issued within 30 days of the tax point, and that a less-detailed invoice is allowed below a set value. Other countries have similar but different lists (for example GST tax-invoice rules). Use the local official source.

## In the script
- `--tax-rate <rate>`: only after confirmation.
- `tax.label` in `selection.json`: use the local name, for example "GST", "VAT" or "Sales tax".
- With no rate, the quote says "as applicable, added at invoice" and shows the total excluding tax.
