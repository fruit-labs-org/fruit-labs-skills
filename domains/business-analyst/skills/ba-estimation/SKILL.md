---
name: ba-estimation
description: Produces effort, cost and timeline estimates as ranges with stated confidence - three-point/PERT with P50/P80/P90 (tested script with Monte Carlo), analogous and bottom-up WBS estimating, T-shirt sizes converted to ranges, contingency, cone of uncertainty, and a written assumptions and exclusions list. Cost uses rate placeholders only. Use when the user asks "how long will this take", "estimate this project", "effort estimate", "cost estimate", "timeline", "PERT", "three-point estimate", "T-shirt sizing", "give the client a quote range", "P80", or "how much contingency".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-analyst
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Effort, cost and timeline estimation

You get an estimate that is a range with a stated confidence (P50/P80/P90), built bottom-up from a work breakdown with three-point values, cross-checked by analogy, with contingency sized to the remaining uncertainty and an explicit assumptions and exclusions list. Calculations come from `scripts/pert_estimate.py` so they are reproducible. Money is shown only as effort x `<rate placeholder>` unless the user supplies their own rates. The approach follows standard three-point/PERT practice, McConnell's cone of uncertainty, and the Estimation technique in BABOK v3 (top-down, bottom-up, parametric, rough order of magnitude, PERT and others).

## Intake
1. **What exactly is being estimated, and how firm is the scope?** Default: use the BRD/backlog; if scope is only an idea, give an order-of-magnitude range and say so (cone of uncertainty: early estimates can be off by 4x either way).
2. **Effort, duration, cost, or all three?** Default: effort first (person-days), then duration from team capacity, then cost as effort x `<rate>` placeholders.
3. **Who estimates?** Default: the people who will do the work give the three points; the BA facilitates and challenges. If only you, label it "analyst estimate, not team-validated".
4. **Team and capacity?** Default: ask for team size and availability; assume 6 productive hours/day and ~70-80% availability for project work until told otherwise (state it as an assumption).
5. **Confidence level to commit at?** Default: plan and commit at P80; show P50 as the target, P90 for worst-case planning.
6. **Reference data?** (past projects, velocity). Default: use it for an analogous cross-check if available; otherwise note the gap.

## Output levels
- `quick`: T-shirt sizes per epic converted to a total range with assumptions (5 lines).
- `standard` (default): WBS with three-point values, script output (per-task expected and SD, totals, P50/P80/P90 with Monte Carlo), contingency, duration, assumptions/exclusions, client summary bullets.
- `detailed`: standard + analogous cross-check, risk-driven contingency per risk, phasing/milestones, resource loading.
- `expert`: detailed + calibration against past actuals, correlation/merge-bias discussion, re-estimate plan at each phase gate, parametric cross-check (e.g. COCOMO II-style model) only if calibrated data exists.
- Audience: `beginner` explains P50/P80 in one line; `pro` terse; `client-ready` shows ranges, assumptions and exclusions only.

## Workflow
1. **Fix the scope baseline** being estimated (document + version). No baseline, no estimate - give an order-of-magnitude range instead and label it.
2. **Build the WBS.** Deliverable-oriented, 100% of scope incl. analysis, design, build, test, data migration, deployment, training, hypercare, project management. Lowest level: 1-10 person-days per task. Missing "invisible" work (environments, reviews, UAT support, defect fixing) is the most common reason for overruns.
3. **Three points per task** from the doer: optimistic (everything goes right, ~1 in 20 chance of beating it), most likely, pessimistic (realistic bad case, not a catastrophe). Check O <= M <= P. Wide P/O ratios flag uncertainty to discuss, not to hide.
4. **Run the script** (save tasks as CSV: `id,task,optimistic,likely,pessimistic,unit`):
   ```
   python3 scripts/pert_estimate.py tasks.csv --mc 20000 --seed 42
   python3 scripts/pert_estimate.py tasks.csv --mc 20000 --seed 42 --format md --out estimate.md
   ```
   PERT expected = (O + 4M + P) / 6; SD = (P - O) / 6; total SD = sqrt(sum of variances), assuming independent tasks. The normal approximation is rough below ~20-30 tasks, so use the Monte Carlo percentiles for the headline.
5. **Cross-check by analogy.** Compare with a similar past project scaled by size drivers (screens, integrations, reports, user roles). If bottom-up and analogy differ by >25%, find out why before publishing.
6. **T-shirt to range** (early or epic-level): agree team-specific ranges, e.g. S = 2-5 d, M = 5-15 d, L = 15-40 d, XL = split before estimating. Sum minimum and maximum separately; never average sizes.
7. **Contingency.** Two parts: (a) estimate uncertainty = P80 - P50 (from the script); (b) risk contingency for specific risks = sum of probability x impact for risks in the register (`ba-risk-change-control`). Management reserve for unknown-unknowns is the sponsor's call; show it separately.
8. **Duration.** Effort / (people x productive days) gives a lower bound; add dependencies, review gates, procurement and holidays. The critical path, not total effort, sets the date.
9. **Cost.** `effort (person-days) x <role rate placeholder>` per role + non-labour items as `<placeholder>`. Never insert real rates or prices unless the user provides them.
10. **Write assumptions and exclusions** (`references/presenting-estimates.md`). Every assumption has an owner and what happens to the estimate if it's false.
11. **Review gate.** Present the range to the sponsor for approval before anyone commits a date or a price. Re-estimate at each phase gate as the cone narrows.

## Quality bar
- [ ] WBS covers 100% of scope including non-build work (test, migration, deployment, training, PM, hypercare).
- [ ] Every task has O <= M <= P from the person doing the work (or labelled analyst estimate).
- [ ] Figures come from the script output (command and output shown), seed recorded.
- [ ] Headline is a range with confidence (P50 and P80 at least), never a single number.
- [ ] Analogous cross-check done or its absence stated.
- [ ] Contingency split into estimate uncertainty and named-risk contingency; reserve shown separately.
- [ ] Duration accounts for capacity, dependencies and calendar, not effort / headcount alone.
- [ ] Cost uses placeholders unless the user supplied rates; no invented prices.
- [ ] Assumptions (with owner and impact if false) and exclusions listed.
- [ ] Estimate references a scope baseline version; re-estimate trigger stated.

## Common mistakes
- **Single-number estimates.** It becomes the commitment, and it's usually close to P20-P30. Fix: ranges with confidence.
- **Summing "most likely" values.** Skewed tasks mean the sum of M is below the real median; the script prints this warning. Fix: PERT/Monte Carlo totals.
- **Padding every task silently.** Hidden contingency gets spent (Parkinson's law) and can't be managed. Fix: honest three points + visible contingency.
- **Forgetting non-development work.** Fix: WBS checklist in `references/techniques.md`.
- **Assuming independence.** One shared root cause (new tech, unclear rules) hits many tasks at once; the real range is wider. Fix: say so; widen P for correlated tasks; model the risk explicitly.
- **Duration = effort / people.** Ignores dependencies, onboarding and communication overhead. Fix: schedule with the critical path.
- **Estimating before scope is baselined.** Fix: order-of-magnitude range labelled with the cone of uncertainty, then a proper estimate after the BRD gate.
- **Anchoring.** Someone says "about 3 months" first. Fix: collect three-point estimates independently (silent first round), then discuss differences.

## Verify before done
1. `python3 -m py_compile scripts/pert_estimate.py` (passes).
2. Run the script on the real CSV and show the output block with seed and trials. Tested reference run on the example: `python3 scripts/pert_estimate.py examples/tasks.example.csv --mc 20000 --seed 42` -> `TOTAL (12 tasks, days) 44 70 141 77.5 5.0`, `Normal approximation: P50=77.5 P80=81.7 P90=83.9`, `Monte Carlo (20000 trials, pert, seed 42): P50=77.3 P80=82.0 P90=84.4`.
3. Check the WBS against the non-build checklist; zero missing categories or a reason.
4. Every assumption has an owner; every exclusion is specific.
5. Money scan: no currency figures unless user-supplied.

## Handover
- `tasks.csv` (WBS with three points), `estimate.md` (script output)
- `estimate-summary.md`: range, confidence, contingency, duration, cost formula, assumptions, exclusions, re-estimate triggers
- Client summary as plain bullets (pasteable), e.g.:
  - Effort: 77-82 person-days (P50-P80); we recommend planning at P80
  - Duration: <n-m> weeks with <team>, assuming <key assumption>
  - Cost: effort x agreed rates (not included here)
  - Excludes: <items>
  - Valid while: scope baseline v1.0 unchanged; re-estimate at design sign-off

## Examples
1. "Estimate this backlog of 14 epics for a customer portal. The team is 4 developers and 1 tester." -> WBS, three-point CSV, script output with P50/P80/P90, duration with capacity, assumptions/exclusions.
2. "The client wants one number for the quote. How do I present this?" -> Range-based summary at P80 with assumptions, exclusions and change-control wording; explains why not a single number.
3. "T-shirt size these 8 features and give me a total range." -> Agreed size ranges, min/max totals, conversion caveats, next step to three-point estimates.
4. "How much contingency should we add?" -> Uncertainty contingency from P80-P50 plus risk-based contingency from the register, reserve shown separately.

## References
- `references/techniques.md` - PERT maths, Monte Carlo, analogous, bottom-up WBS checklist, T-shirt ranges, parametric models, cone of uncertainty. Read when choosing a technique.
- `references/presenting-estimates.md` - assumptions/exclusions template, client wording, re-estimate triggers.
- `scripts/pert_estimate.py` - tested stdlib roll-up; `examples/tasks.example.csv` - sample input.
- `references/sources.md` - URLs.
