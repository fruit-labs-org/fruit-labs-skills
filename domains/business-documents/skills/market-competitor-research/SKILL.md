---
name: market-competitor-research
description: Produces a market and competitor research report with TAM/SAM/SOM sizing (method shown, top-down and bottom-up), a competitor matrix, positioning map, SWOT and Porter's five forces where useful, with every number cited and dated and every assumption labelled. Use when the user asks for "market research", "competitor analysis", "market size", "TAM SAM SOM", "who are my competitors", "industry analysis", "feasibility study market section" or "landscape report" for a startup, product, pitch deck or business plan.
license: MIT
metadata:
  author: Fruit Labs
  domain: business-documents
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Market and competitor research report

You get a decision-ready research report. It sizes the market with a visible method, maps the real alternatives a customer would choose instead, and ends with a clear positioning recommendation. Every number carries a source and the date it refers to. Every estimate is labelled as an assumption with its range. A reader can rebuild the arithmetic from the page. The standard follows the market-research and competitive-analysis checklists that small-business agencies publish (demand, size, location, saturation, pricing, barriers to entry). It uses Porter's five forces read as a whole, not as a checklist.

## Intake

1. **Decision**: what will this report be used for (an investor deck, entering a market, pricing, a product roadmap)? Default: an investor deck, which needs SOM and a competitor slide.
2. **Offer and customer**: what is sold, to whom, and at what price point? Default: ask. This is the one question you can't skip, because bottom-up sizing needs a unit and a price.
3. **Geography and time**: which countries or regions, and which year? Default: the launch country or countries, current year, and a 3–5 year horizon.
4. **Known competitors**: any names the user already has in mind? Default: build the list from search. Include the status quo (spreadsheets, agencies, doing nothing).
5. **Depth**: a desk research only, or are customer interviews possible? Default: desk research plus a 5–10 question interview script for the user to run.
6. **Output**: a report, deck slides, or a business plan section? Default: a Markdown report plus a 3-slide summary (market, competition, positioning).

## Output levels

- **quick**: a one-page brief with a bottom-up SOM, 5 competitors in a bulleted list, and a positioning line.
- **standard** (default): the full report from `references/report-template.md`. It has a TAM/SAM/SOM with both methods, a matrix of 5–10 competitors, a positioning map, SWOT, and sources.
- **detailed**: the standard report plus Porter's five forces, pricing benchmarks, segment deep-dives, and an interview script and synthesis.
- **expert**: the detailed report plus a scenario model (low/base/high), sensitivity on the 2–3 key drivers, and an evidence-grade label on every number.
- **Audience switch**: `beginner` defines the terms inline. `pro` gives the tables and math. `client-ready` delivers a polished document with an executive summary first and sources as footnotes.

## Workflow

1. **Frame it.** Write the decision question in one line and the customer definition (who, where, the buying unit). Get the user's OK on it: this is review gate 1, and it's cheaper than redoing the research.
2. **Collect sources.** Search official statistics first (national statistics offices, industry regulators, trade bodies, public company filings). Then analyst summaries, then press. Log each number in a source table: value, unit, geography, year it refers to, URL, accessed date, and grade (A official or filing, B analyst or trade body, C press or blog). Analyst "market size" headlines often disagree by 2–5× because their definitions differ. Record the definition each one uses.
3. **Size the market** (`references/sizing-methods.md`):
   - **Bottom-up** (primary): number of target buyers × adoption or reach % × price × purchase frequency.
   - **Top-down** (cross-check): an industry total from a source × the share that matches the segment × the share in the geography.
   - TAM = everyone with the need, priced at your model. SAM = the part your product and channels can actually serve. SOM = what you can realistically win in 3–5 years, given your capacity and the share benchmarks.
   - If bottom-up and top-down differ by more than about 3×, explain why or fix the assumption.
4. **Competitor set.** List direct, indirect and status-quo alternatives. For each, record the offer, target customer, pricing model (and public price if listed, with date), channels, strengths, weaknesses, and evidence (review sites, their website, filings). Use `references/competitor-matrix.md`.
5. **Frameworks, only where they add insight.** SWOT for the user's own position. Five forces when deciding whether to enter or how to price. A positioning map on the two axes buyers actually trade off (not "quality vs price" by default).
6. **Synthesis.** 3–5 findings, each with a "so what" and its evidence. Then the recommended position and the risks.
7. **Review gate 2.** Share the executive summary and key numbers as a plain bulleted list before polishing.
8. **Write and render** the report. Every figure gets a footnote or inline citation, for example "(Source, 2025, accessed 2026-12-18)".

## Quality bar

- [ ] Every number has a source, the year it refers to, and an access date. Nothing is uncited.
- [ ] Every assumption is labelled `Assumption:` with its value, range and reasoning.
- [ ] TAM ≥ SAM ≥ SOM, each with its formula written out and the units consistent (yearly revenue, one currency, one year).
- [ ] The bottom-up and top-down estimates are both shown, and the gap is explained.
- [ ] The SOM is defended by capacity (sales, production, funding) and not "1% of a big market".
- [ ] There are at least 5 competitors, including at least one indirect and the status quo.
- [ ] The competitor facts are dated, with prices marked "as listed on <date>".
- [ ] The frameworks lead to conclusions. No empty SWOT boxes or generic forces.
- [ ] The executive summary answers the decision question in 5 bullets or fewer.
- [ ] Customer research (where it was done) is reported as counts ("7 of 10 interviewees"), not percentages of tiny samples.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| "1% of a huge market" SOM | Top-down only | Build bottom-up from countable buyers and your capacity. |
| Mixed years and currencies | Pasting numbers from many reports | Normalise them to one year and currency, and state the conversion and its date. |
| An analyst headline used as TAM | Its definition doesn't match the offer | Read the definition and keep only the matching segments. |
| "We have no competitors" | Only looking at look-alike products | Add substitutes, in-house solutions, agencies and doing nothing. |
| A matrix full of ✓ for us, ✗ for them | Bias | Use evidence per cell. Show where competitors genuinely win. |
| Stale prices | Copying from old articles | Check the live pricing page, and date it. Otherwise write "not public". |
| Invented numbers to fill gaps | Pressure to look complete | Write "No reliable data found". Give a labelled assumption with a range. |
| SWOT as a framework dump | Ticking boxes | Cut it unless each item leads to an action. |

## Verify before done

1. Recompute every sizing formula (the agent runs the arithmetic, for example in `python3 -c`, and shows it).
2. Check that each number in the report appears in the source table, with a URL that loads.
3. Grep for unlabelled estimates: search for "approximately", "about" and "~" and confirm each one is cited or labelled `Assumption`.
4. Read the summary against the decision question from step 1.

## Handover

- `research-report.md` (and PDF), with the executive summary, sizing, matrix, frameworks and recommendations
- `sources.csv` or the source table (value, year, URL, accessed date, grade)
- `sizing.md`, with the formulas and assumptions, so the numbers can be updated
- An interview script, if one was made
- A 5-bullet summary as a plain list, for pasting into a message or deck

## Examples

1. "TAM SAM SOM for a B2B invoicing app for small clinics in two countries." Gets a bottom-up from the clinic counts in official statistics, a top-down cross-check, a SOM tied to sales capacity, and sources dated.
2. "Who are my competitors for a home-baked dessert delivery brand in my city? Make a matrix." Gets 8 competitors including supermarkets and cafes, a matrix with dated prices or "not public", and a positioning map.
3. "Market section for my business plan, I'm opening a co-working space." Gets local demand drivers, saturation, a pricing benchmark, barriers, and five forces in short form.
4. "Quick competitor scan for my pitch deck's competition slide." Gets the quick level: 5 competitors, 2 axes, and a one-line positioning statement.

## References

- `references/sizing-methods.md`: TAM/SAM/SOM formulas, a worked example with fake numbers, and sanity checks. Read it at step 3.
- `references/competitor-matrix.md`: the matrix columns, evidence sources, positioning-map axes, SWOT and five forces prompts. Read it at steps 4–5.
- `references/report-template.md`: the report outline and the source-table format. Read it at step 8.
- `references/sources.md`: the frameworks and official guidance used.
