---
name: quotation-proposal-builder
description: Turns a service catalogue and a client brief into a priced quotation or commercial proposal with line items, discount, tax line, payment schedule, timeline and milestones, revision rounds, a bug-fix window, source-file release, validity, assumptions, exclusions and sign-off. Use when the user asks to "make a quote", "prepare a quotation", "price this project", "estimate for a client", "proposal with pricing", "payment terms", "milestone payments" or "how much should the quote say". Ships a tested stdlib script that computes the totals.
license: MIT
metadata:
  author: Fruit Labs
  domain: business-documents
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Quotation and proposal builder

You get a client-ready quotation (Markdown, then PDF or doc) built from the user's own service catalogue. The quote is the contract in small: it prices only listed scope, its maths is computed by a script rather than typed, and it carries the terms that prevent the classic disputes (endless revisions, unpaid final invoices, "small" changes, bugs vs new features). Tax is a labelled line the user's accountant confirms. Legal wording is a checklist, not legal advice: tell the user to have their standard terms reviewed by a lawyer once and then reuse them.

## Intake

Ask only what changes the quote. If the user says "you decide", use the default.

1. **Catalogue**: do you have a list of services with your prices? Default: build `catalogue.json` from their past quotes or invoices. If none exists, use `<price>` placeholders and never invent rates.
2. **Scope**: which items, and how many of each (pages, screens, videos, hours)? Default: the smallest scope that meets the stated goal, with the rest listed as optional add-ons.
3. **Payment plan**: advance, milestones or on delivery? Default: `split-50-50` for jobs under about 4 weeks and `milestone-40-30-30` for longer ones. Use `advance` for new or overseas clients and small jobs.
4. **Tax**: are you registered for GST, VAT or sales tax, and at what rate? Default: no rate, which prints "tax as applicable" and a total that excludes tax. Tell the user to confirm with an accountant.
5. **Revisions and support**: how many rounds are included, the price of an extra round, and the length of the bug-fix window? Default: 2 rounds per deliverable, extra rounds at `<price>`, and a 30-day bug-fix window.
6. **Validity and start**: how long does the price hold, and when can work start? Default: 30 days, with work starting after acceptance and the first payment.
7. **Format**: plain quote or full proposal (adds context, approach and case studies)? Default: plain quote. Use a proposal only when the client compares vendors or asked for one.

## Output levels

- **quick**: a priced line-item table, totals and payment split. Use it for a chat reply or a repeat client.
- **standard** (default): the full quote from the script, covering scope, totals, schedule, timeline, terms, assumptions, exclusions and acceptance.
- **detailed**: the standard quote plus 2–3 tier options (Essential, Recommended, Complete) and optional add-ons. Add a short cover message.
- **expert**: a full proposal. Add context and goals, approach, team and process, risks, and case-study slots. Wrap the standard quote as the pricing section and add a separate terms annex.
- **Audience switch**: `beginner` adds a "how to read this quote" note. `pro` gives terse lines. `client-ready` (default for anything sent) is polished, with no internal notes and no placeholders left.

## Workflow

1. **Collect the catalogue.** Write `catalogue.json` with `id`, `name`, `description`, `unit` and `unit_price` (see `examples/catalogue.example.json`). Prices come only from the user.
2. **Map the brief to line items.** One deliverable per line. Each line must be countable ("5 pages", not "website"). Anything vague goes into Assumptions or becomes a question.
3. **Write `selection.json`** with the items and quantities, discount, `payment_plan`, milestones, terms, assumptions and exclusions. Start from `examples/selection.example.json`.
4. **Review gate 1: scope.** Before pricing, show the user the plain bulleted scope list and get a yes. Repricing after the client has seen a number costs trust.
5. **Compute the quote.** Never do the arithmetic by hand:
   ```bash
   python3 scripts/build_quote.py catalogue.json selection.json --out quote.md
   # with a tax rate the user confirmed with their accountant:
   python3 scripts/build_quote.py catalogue.json selection.json --tax-rate <rate> --out quote.md
   ```
   The script uses Decimal maths and rounds half-up to 2 places. The last payment stage absorbs rounding, so the stages add up to the total exactly. Plans: `advance`, `split-50-50`, `milestone-40-30-30`, `on-delivery`, or a custom list whose percentages must add up to 100. It refuses to overwrite `--out` unless you pass `--overwrite`.
6. **Add the terms block.** Take the clauses from `references/terms-clauses.md`. The required ones are revision rounds and the extra-round price, source files after full payment, the bug-fix window with a bug vs change-request definition, validity, the late-payment line, and acceptance.
7. **Tax check.** Go through `references/tax-checklist.md`. If the user has no registration, or isn't sure, ship "tax as applicable".
8. **Render.** Turn the Markdown into a PDF or doc with the user's own tool (doc editor, `pandoc` if installed, or print to PDF from a browser). Put the quote number in the file name: `Q-2026-001_<client>_quote.pdf`.
9. **Review gate 2: send.** Show the rendered PDF pages and the totals to the user before anything goes out. The user sends it, never the agent.
10. **After acceptance.** Archive the signed or "Approved" reply. Raise the advance invoice. Turn the milestones into calendar dates.

## Quality bar

- [ ] Every price traces to the user's catalogue or their explicit instruction. No invented rates.
- [ ] Totals come from `build_quote.py` output. Subtotal − discount + tax = total, and the stages add up to the total.
- [ ] Each line item is a countable deliverable with a unit and quantity.
- [ ] Tax is a separate line, either with a confirmed rate or "as applicable". The tax registration field is filled in or flagged (see the tax checklist).
- [ ] The quote has a payment schedule with a trigger for each stage, and the first payment comes before work starts.
- [ ] The quote states the revision rounds included, what counts as one round, and the price of an extra round.
- [ ] It says source files are released after full payment.
- [ ] It sets a bug-fix window (default 30 days) and defines bug vs change request.
- [ ] It gives a validity period and a quote number and date.
- [ ] It lists assumptions (client inputs and feedback time) and exclusions (third-party fees, unlisted items).
- [ ] It has an acceptance method (signature or written "Approved").
- [ ] No placeholders such as `<price>` or `<client>` are left in the client-ready version (`grep -n '<' quote.md`).
- [ ] The user has been told to get their standard terms and tax treatment reviewed by a professional.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Endless "small tweaks" | Revisions not counted or defined | Define a round as one consolidated list of changes. Price extra rounds up front. |
| Final payment never arrives | Files released on delivery | Release source files only after full payment, and keep the final stage before the handover. |
| "This is a bug" for every new idea | No definition | Bug = doesn't work as agreed in the quote. Everything else is a change request, quoted separately. |
| Lump sum "Website: X" | Speed | Itemise by unit so scope changes reprice cleanly. |
| Arithmetic errors, stages ≠ total | Hand maths, percent rounding | Use the script. The last stage absorbs rounding. |
| Wrong or missing tax | Guessing rates or registrations | Leave the rate unset ("as applicable") until the accountant confirms it. |
| Old quote accepted at old prices | No validity | Always set a validity period. Requote after it expires. |
| Timeline slips blamed on you | Feedback delays not covered | State the feedback window. Dates move by the delay. |
| Third-party costs absorbed | Not excluded | Exclude hosting, licences, stock and ad spend. The client pays these directly. |
| Proposal for a repeat client | Over-delivery | For a repeat client, send a quick quote plus a short message. |

## Verify before done

1. `python3 -m py_compile scripts/build_quote.py` prints nothing.
2. Run the build command. Show the totals block and the payment schedule to the user. Check by hand that the stages add up to the total.
3. `grep -n '<' quote.md` finds no leftover placeholders in a client-ready file.
4. Render the PDF and show the pages. Check that tables don't overflow and the totals are on one page.
5. Read the quote against the intake answers: scope, payment plan, rounds, window, validity.

## Handover

- `quote.md` and the rendered `Q-<no>_<client>_quote.pdf`
- `catalogue.json` and `selection.json`, so the next quote is a 2-minute edit
- A short cover message, from the `professional-messages` skill: one ask ("Reply 'Approved' to book the start date")
- A plain bulleted summary for the user: the total, the payment stages, the validity end date and the open questions

## Examples

1. "Quote for a 5-page website with logo and copy for 3 pages, 50/50 payment, my catalogue is attached." Gets `selection.json`, the script output, and a PDF-ready quote with the standard terms.
2. "Make three options (basic, recommended, full) for a mobile app MVP, milestone payments." Gets a detailed level with three selections built, a side-by-side summary, and milestone-40-30-30 on each.
3. "Client wants to pay only on delivery and asks for source files. What should the terms say?" Gets the trade-offs explained, a recommended split or advance, and the source-files-after-full-payment clause.
4. "Add 18% tax and a 10% discount to this quote." Asks the user to confirm the rate with their accountant, then reruns the script with `--tax-rate 18` and a percent discount.

## References

- `references/terms-clauses.md`: copy-ready clauses (revisions, bug window, source files, late payment, cancellation, IP). Read it at step 6.
- `references/tax-checklist.md`: generic GST, VAT and sales tax fields and questions for the accountant. Read it at step 7.
- `references/pricing-structure.md`: tiers, discounts, deposits, how to present options. Read it at the detailed or expert level.
- `examples/`: the sample catalogue, selection and generated `quote.example.md`. All prices are fake.
- `references/sources.md`: the official sources behind the tax and late-payment points.
