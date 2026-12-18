---
name: business-plan-proposal
description: Writes a business plan (traditional or lean), a business proposal to win a specific client or contract, or a company profile, with a decision guide for which one fits. Financial sections give structure and assumptions only and send the user to professional review. Use when the user asks for a "business plan", "plan for a bank loan", "lean plan", "business model canvas", "business proposal", "proposal for a client", "tender response", "company profile", "about our company document" or "capability statement".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-documents
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Business plan, business proposal, company profile

This skill covers three related documents. Each is written for one reader and one decision: a lender or investor deciding whether to fund (business plan), a buyer deciding whether to hire you (proposal), or anyone deciding whether to trust you (company profile). The plan follows the section structure the U.S. Small Business Administration recommends: traditional for financing, or lean, one page or a business model canvas, for planning. Every claim is evidenced, and every projection is labelled with its assumptions. The financial sections give the structure. Any numbers come from the user, and the user is told to have them reviewed by an accountant or financial adviser before relying on them or submitting them.

## Which document? (decision guide)

| The reader is... | They decide... | Write | Length |
|---|---|---|---|
| A bank, lender, grant body or investor | To fund the business | **Traditional business plan** | 15–40 pages + appendix |
| The founders or team, planning | What to do next | **Lean plan** (canvas or one page) | 1–2 pages |
| A specific client or contracting authority | To hire you for this job | **Business proposal** | 4–15 pages |
| Prospects, partners, procurement lists | Whether you're credible | **Company profile** | 2–8 pages |
| Investors at first contact | To take a meeting | Use the `pitch-deck` skill | at most 15 slides |
| A client who has already agreed scope and wants a price | To accept the price | Use `quotation-proposal-builder` | 1–3 pages |

## Intake

1. **Which document** (use the guide above), and who exactly reads it? Default: infer it from the request. If the user asks for "a plan for the bank", that's a traditional plan.
2. **The decision you want**: the amount and type of funding, the contract to win, or the listing to get onto? Default: ask. If unknown, write `<ask>` and flag it.
3. **Facts you have**: the business stage, revenue history, team, customers and pricing? Default: use only what's given. Gaps become `[TO CONFIRM]` markers, never invented content.
4. **Requirements**: does a lender, grant or tender (an RFP, a request for proposal) set a template, page limit or scoring criteria? Default: none known. If there's an RFP, its structure overrides this skill's.
5. **Inputs to reuse**: market research, a quote, past projects? Default: pull the market section from `market-competitor-research` and the pricing from `quotation-proposal-builder`.
6. **Output format**: a doc, PDF, or a Markdown draft? Default: a Markdown draft, then a PDF once approved.

## Output levels

- **quick**: an outline, plus a 1-page executive summary (or for a profile, a 1-page version).
- **standard** (default): the full document in the chosen structure, with `[TO CONFIRM]` markers and a financial assumptions table (no invented figures).
- **detailed**: the standard document plus appendices (CVs, letters of support, case studies), a risk register, and a milestones timeline.
- **expert**: the detailed document plus scenario structure (low/base/high) for the financial model, a compliance matrix against the tender or lender criteria, and an executive summary rewritten for each audience.
- **Audience switch**: `beginner` explains each section's purpose. `pro` gives the content only. `client-ready` delivers polished text, no markers left, and a formatted PDF.

## Workflow

1. **Choose the document** with the decision guide. Confirm the reader and the ask in one line.
2. **Outline** (review gate 1). Pick the section list from the right reference: `references/business-plan.md`, `references/proposal.md` or `references/company-profile.md`. If there's an RFP, mirror its headings and numbering exactly, and build a compliance matrix (requirement → section → page).
3. **Evidence log.** For each claim, note its proof (a customer number, a case study, a certificate, a cited statistic). Anything without proof gets softened or removed.
4. **Draft the sections.** Write the executive summary last. Use short paragraphs, bullets for lists, and tables only for numbers.
5. **Financial section: structure only.** Lay out the tables (startup costs, 12-month cash flow, 3–5 year P&L summary, break-even, funding sources and uses). Fill in only the user's numbers. Add an assumptions table, and the line: "These projections are prepared from the owner's assumptions and should be reviewed by a qualified accountant or financial adviser." Never invent revenue, margins or valuations.
6. **Legal items.** Mention the licences, registrations and insurance the business has or needs as a checklist for the user to confirm with a professional. Don't state legal requirements as fact for a jurisdiction you haven't verified.
7. **Review gate 2.** Share the summary and the `[TO CONFIRM]` list as plain bullets. Fill in the gaps.
8. **Render and proof.** Export the PDF, look at every page, check the page limit and the headings against the RFP or lender list.

## Quality bar

- [ ] The document type matches the reader and decision (decision guide followed).
- [ ] The executive summary stands alone: who you are, the offer, the market, the ask, and why you, in 1 page or less.
- [ ] A traditional plan covers the SBA core sections (executive summary, company description, market analysis, organisation and management, products or services, marketing and sales, funding request, financial projections, appendix).
- [ ] A proposal mirrors the client's stated needs and RFP headings, with a compliance matrix where it's scored.
- [ ] Every claim is evidenced. Case studies are real and anonymised if needed.
- [ ] The financials have an assumptions table, labelled projections, no invented figures, and the professional-review line.
- [ ] No `[TO CONFIRM]` markers are left in the client-ready version.
- [ ] Page limits, file format and naming rules from the requester are met.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| A 40-page plan for a planning conversation | The wrong document | Use the lean plan or canvas. Save the traditional plan for financing. |
| A proposal that talks about "us" for 5 pages | Template habit | Open with the client's problem and goals, in their words. Put the credentials later. |
| Ignoring the RFP structure | Reusing an old proposal | Mirror the headings. Evaluators score against their own list. |
| Hockey-stick projections with no drivers | Optimism | Build them from the drivers (customers × price × frequency), with ranges. Get them reviewed. |
| A company profile full of adjectives | No proof | Use numbers, named services, process, certifications and anonymised case studies. |
| Copying a sample plan's market numbers | Speed | Use fresh, cited, dated numbers from the research skill. |
| Legal claims ("no licence needed") | Guessing | Turn them into a checklist item for a professional to confirm. |

## Verify before done

1. Tick each heading against the chosen checklist (SBA sections, the RFP list, or the profile outline). Show the tick list.
2. `grep -n 'TO CONFIRM\|<' draft.md` returns nothing for the client-ready version. Otherwise, list what's still open.
3. Recompute any totals in the financial tables (`python3 -c` or a spreadsheet formula check).
4. Render the PDF. Check the page count against the limit, the headings and the tables.

## Handover

- `business-plan.md` / `proposal.md` / `company-profile.md` and the PDF
- `assumptions.md` (the financial assumptions and sources) and the compliance matrix (proposals)
- A plain bulleted list: open items, the professional reviews needed (accountant, lawyer), and the submission deadline

## Examples

1. "Business plan for a bank loan to open a bakery-cafe." Gets a traditional plan with the SBA sections, local market research, and financial tables with assumptions and the accountant-review note.
2. "Write a proposal to win a website redesign for a university department, RFP attached." Gets mirrored RFP headings, a compliance matrix, the approach, timeline and team, and pricing from the quote skill.
3. "Company profile for our 12-person engineering consultancy." Gets 4–6 pages: overview, services, sectors, process, certifications, anonymised case studies, and contact.
4. "Lean plan for my side project before I quit my job." Gets a one-page plan or canvas with the riskiest assumptions and the next 90-day milestones.

## References

- `references/business-plan.md`: the traditional and lean structures, section prompts, and the financial table skeletons. Read it for plans.
- `references/proposal.md`: the proposal outline, compliance matrix, and win themes. Read it for proposals.
- `references/company-profile.md`: the profile outline and proof checklist. Read it for profiles.
- `references/sources.md`: SBA guidance and other sources.
