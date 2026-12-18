# Business documents: cheat sheet

## Every document
- One reader, one decision. Write them down before writing anything else.
- Clarify only what changes the result. Offer a recommended default for every question.
- Review gates: get the outline, storyline or scope approved before the expensive work, and the quote approved before work starts.
- Nothing is done without proof: show the rendered PDF pages and the computed totals.
- Numbers: cite the source, the year the number refers to, and the date you accessed it. Label estimates `Assumption:` with a range.
- Never invent achievements, metrics, clients, logos, prices or rates.
- Finance, tax and legal: give the structure and a checklist, then send the user to a professional for review.
- Client summaries go out as plain bulleted lists, not tables, so the client can paste them into messages.
- No placeholders in client-ready files: `grep -n '<\|TO CONFIRM' file.md`.
- The agent drafts. The user sends. Never post, email or submit on the user's behalf.

## Market research
- Size bottom-up first: buyers × price × frequency. Cross-check top-down. Explain any gap above 3×.
- TAM ≥ SAM ≥ SOM in one unit (yearly revenue, one currency, one year).
- The SOM is limited by capacity (sales, production), not by "1% of the market".
- Competitors include indirect players and the status quo. Date every price you show.
- Porter's five forces are read together, not one at a time.

## Pitch deck
- 15 main slides or fewer. Everything else goes in the appendix (10 or fewer).
- Each headline is a claim sentence, and the headlines alone tell the story.
- One idea per slide, about 30 body words, one visual. Notes of 60–120 words per slide.
- The ask slide covers the amount, use of funds and milestones. Investors skim in under 3 minutes (DocSend).
- Marp: `npx @marp-team/marp-cli@latest deck.md --pdf` (needs Chrome, Edge or Firefox). Notes are `<!-- -->`.

## Plans, proposals, profiles
- Financing → traditional plan (SBA sections). Planning → lean plan or canvas. Winning a job → proposal. Credibility → company profile.
- With an RFP, mirror its headings exactly and add a compliance matrix.
- Financial tables come from the user's numbers. Add an assumptions table and the line "review with an accountant".

## CV and LinkedIn
- Bullet = verb + what + how + result. No invented numbers. Mark the unsure ones `[confirm]`.
- ATS: one column, standard headings, no tables, text boxes or images, DOCX or text-based PDF.
- Put the exact target title in the headline (if truthful). Show keywords in context.
- LinkedIn headline: 220 characters or fewer. About: 2,600 or fewer. Count them.
- Prove it's parseable: extract the text and read it in order.

## Quotes
- Catalogue → selection → `python3 scripts/build_quote.py catalogue.json selection.json --out quote.md`.
- Line items must be countable. Anything vague goes into assumptions or exclusions.
- Payment: advance, 50/50, or 40/30/30 milestones. The first payment comes before work starts.
- Tax: "as applicable" until the accountant confirms the rate. Then use `--tax-rate`.
- Revisions: state the rounds included and the price of an extra round. A round is one consolidated list.
- Source files are released after full payment.
- A 30-day bug-fix window: a bug doesn't work as agreed, and anything new is a change request.
- Always set a validity period (30 days), assumptions, exclusions and acceptance.

## Client messages
- Context → point → one ask → sign-off. Under 120 words for email, under 60 for chat.
- No emoji, no "just checking in", no grovelling. Apologise once, only for your own fault.
- Each follow-up adds something new: a date, an option or a consequence. Step up firmness one level each time.
- Payment chases carry the invoice number, amount, due date and how to pay in every message.
- Scope creep: name the agreed scope, then offer a change request, a swap or phase 2.
