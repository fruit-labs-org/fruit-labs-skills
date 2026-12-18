---
name: ba-gap-feasibility-analysis
description: Runs gap analysis (current vs target state by business capability, with gap type and size) and feasibility analysis across technical, economic, legal, operational and schedule dimensions (TELOS), then compares options with weighted scoring and sensitivity checks and writes a defensible recommendation. Use when the user asks for "gap analysis", "current vs future state", "feasibility study", "is this feasible", "build vs buy", "options analysis", "compare vendors", "weighted scoring matrix", "decision matrix" or "recommend an option".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-analyst
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Gap and feasibility analysis with options

You get a capability-by-capability gap register, a TELOS feasibility assessment with evidence per dimension, an options comparison with weighted scoring that survives a sensitivity check, and a one-page recommendation a sponsor can approve. The method follows BABOK v3 Strategy Analysis (analyse current state, define future state, assess risks, define change strategy) and keeps the "do nothing" baseline in every comparison.

## Intake
1. **What decision must be made, by whom, by when?** Default: sponsor chooses one option to fund; recommendation due before the estimate gate.
2. **What is the target state?** (goals, capability list, requirement log, regulation). Default: derive from the BRD/requirement log; if none, draft target capabilities and get them confirmed first.
3. **Which options are on the table?** Default: always include do nothing (status quo), improve current process/tool, buy/configure a product, build custom; add partner/outsource if relevant.
4. **Hard constraints?** (deadline, regulation, data residency, existing platform contracts). Default: ask; treat unknown legal/regulatory points as "needs specialist review".
5. **Who sets the scoring weights?** Default: the sponsor and 2-3 key stakeholders agree weights before options are scored.
6. **Money figures?** Default: never invent costs or rates. Use placeholders (`<licence cost/yr>`, `<day rate>`) or relative sizes (S/M/L) until the user provides numbers.

## Output levels
- `quick`: gap list (top 10) + one-line feasibility per TELOS dimension + recommendation.
- `standard` (default): capability gap register, TELOS assessment per option, weighted scoring matrix, risks, recommendation.
- `detailed`: standard + evidence log, sensitivity analysis, transition roadmap outline, assumptions register.
- `expert`: detailed + capability heat map, dependency analysis between gaps, decision record (options, criteria, scores, dissent), benefits realisation outline.
- Audience: `beginner` explains TELOS and weighting; `pro` terse; `client-ready` leads with the recommendation and plain bullets.

## Workflow
1. **Frame the decision.** One paragraph: decision, owner, deadline, constraints, what "good" looks like (success measures from the BRD).
2. **List capabilities** (what the business must be able to do, noun + verb: "approve purchase orders", "report spend by cost centre"). 8-25 at level 1-2. Capabilities, not systems or org units: they survive reorganisations and tool changes.
3. **Rate current and target per capability** on a 0-5 maturity scale (0 none, 1 ad hoc/manual, 2 repeatable, 3 defined/standard, 4 measured, 5 optimised) with evidence. Gap = target - current.
4. **Classify each gap** by dimension: process, people/skills, technology, data, policy/governance, partner. Size it (S/M/L) and set priority (link to MoSCoW of the related requirements). Fill `references/gap-template.md`.
5. **Generate options** that close the Must gaps. Each option: description, which gaps it closes fully/partly/not, major dependencies. Always keep "do nothing" as the baseline so the sponsor sees the cost of inaction.
6. **TELOS feasibility per option** using `references/feasibility-checklist.md`:
   - Technical: does the technology exist and fit our architecture, skills, integrations, data volumes?
   - Economic: one-off and running cost vs benefit (placeholders until real figures); payback logic.
   - Legal: regulation, data protection, contracts, licensing, IP. Flag for professional review; never give legal advice.
   - Operational: will people adopt it; does it fit the organisation, support model, processes?
   - Schedule: can it be done by the deadline with known capacity; critical dependencies.
   Rate each: feasible / feasible with conditions / not feasible, with evidence and the condition.
   Any "not feasible" on a hard constraint eliminates the option before scoring.
7. **Weighted scoring** (`references/options-scoring.md`): 5-8 criteria, weights sum to 100, agreed before scoring; score 1-5 with a written anchor per score; weighted total = sum(weight x score). Score with stakeholders, not alone.
8. **Sensitivity check.** Change each top-3 weight by +/-10 points and swap the two closest scores; does the winner change? If yes, say the decision is close and name the criterion it hinges on.
9. **Recommendation** (one page): recommended option, why (top 3 reasons with evidence), conditions, key risks and mitigations, what we're not doing and why, next step and decision needed by date. Then the review gate with the sponsor before any detailed estimate or build commitment.

## Quality bar
- [ ] Current state, future state, gaps and change strategy are all present (BABOK v3 Strategy Analysis tasks).
- [ ] Every capability has current and target ratings with evidence (document, metric or interview ID).
- [ ] Every Must gap is closed by the recommended option or explicitly accepted as open.
- [ ] "Do nothing" is included and scored.
- [ ] All five TELOS dimensions assessed per option, each with evidence and a rating.
- [ ] Weights agreed and recorded before scoring; weights sum to 100; score anchors written.
- [ ] Sensitivity check done and result stated.
- [ ] No invented prices or rates; all money is placeholder or user-supplied with source.
- [ ] Legal/regulatory points flagged for professional review.
- [ ] Recommendation states conditions, risks and the decision required.

## Common mistakes
- **Gaps by system ("need new CRM").** That's a solution, so options are pre-decided. Fix: gaps by capability.
- **Choosing the winner first and back-filling scores.** Stakeholders sense it; trust is lost. Fix: weights before options are scored; score in a group.
- **Too many criteria (15+).** Each weight becomes meaningless and totals converge. Fix: 5-8 criteria that actually differ between options.
- **Double counting** (cost and "value for money" as separate criteria). Fix: one criterion per concern.
- **Skipping operational feasibility.** Technically perfect solutions fail on adoption. Fix: test with the people who will use and support it.
- **Ignoring do-nothing.** The sponsor can't see the cost of waiting. Fix: baseline option.
- **False precision.** "Option B scores 3.47 vs 3.41" decides nothing. Fix: sensitivity check; call it a tie and decide on the hinge criterion.
- **Invented numbers.** Fix: placeholders and ranges; ask for real figures.

## Verify before done
1. Recompute the matrix: weights sum to 100; each weighted total = sum(weight x score) (show a quick `python3 -c` or spreadsheet check).
2. Sensitivity result shown (winner stable or hinge criterion named).
3. Cross-check: list Must gaps and the option(s) closing each; none orphaned.
4. Privacy and money scan: `grep -nE '[$€£¥]|[0-9]+ ?(USD|EUR|GBP|INR|MYR|/hr|per hour|per day)' analysis.md` returns only user-supplied figures with a source.
5. Re-read the intake: decision, owner, deadline and constraints reflected in the recommendation.

## Handover
- `gap-register.md` (or CSV) with ratings and evidence
- `feasibility-telos.md` per option
- `options-matrix.md` with weights, anchors, scores, sensitivity
- `recommendation.md` (one page)
- Client summary as plain bullets: recommendation, top reasons, conditions, risks, decision needed by date

## Examples
1. "Do a gap analysis between how we handle customer complaints today and what the new regulation requires." -> Capability gap register with evidence, classified gaps, legal points flagged for review.
2. "Build vs buy for our field-service scheduling. Give me a feasibility study and a recommendation." -> Options incl. do nothing, TELOS per option, weighted matrix, sensitivity, one-page recommendation.
3. "Score these three vendors against our requirements." -> Agreed criteria and weights (proposed defaults), anchored scores, weighted totals, close-call analysis.
4. "Is it feasible to launch the portal by end of Q2?" -> Schedule and technical feasibility with conditions and the critical dependencies.

## References
- `references/gap-template.md` - capability gap register and maturity scale. Read when building the gap register.
- `references/feasibility-checklist.md` - TELOS questions and evidence per dimension.
- `references/options-scoring.md` - weighted scoring method, anchors, sensitivity, recommendation template.
- `references/sources.md` - URLs.
