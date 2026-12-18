# Estimation techniques

## Decision guide
| Situation | Technique | Typical accuracy note |
|---|---|---|
| Idea only, no requirements | Analogy / order of magnitude, T-shirt | Wide: up to 4x either way early on (cone of uncertainty) |
| Epics known, little detail | T-shirt -> ranges, analogy | Wide; use to decide whether to proceed |
| Requirements baselined, WBS possible | Bottom-up three-point (PERT) + Monte Carlo | Narrower; the basis for commitments |
| Large programme, historical data in-house | Parametric (e.g. COCOMO II-style, function points) as cross-check | Only as good as the calibration |
| Agile team with stable velocity | Story points / throughput forecast | Use for release forecasting; convert to dates with ranges |

## Three-point / PERT
- O = optimistic, M = most likely, P = pessimistic.
- PERT (beta) mean = (O + 4M + P) / 6; triangular mean = (O + M + P) / 3 (more conservative when skewed).
- SD per task = (P - O) / 6.
- Project mean = sum of means; project SD = sqrt(sum of SD^2), if tasks are independent.
- Normal approximation percentiles: P50 = mean, P80 = mean + 0.84 SD, P90 = mean + 1.28 SD, P95 = mean + 1.645 SD.
- Caveats: only as good as the three inputs; normal approximation is weak below ~20-30 tasks; independence rarely holds; PERT path calculations ignore merge bias where several near-critical paths join (the real finish is later than the single critical path suggests).

## Monte Carlo
- Sample each task from its distribution (PERT-beta or triangular), sum per trial, repeat 10,000-50,000 times, read percentiles.
- Fix the seed (`--seed 42`) and record it so others can reproduce.
- Triangular sampling gives fatter right tails than PERT-beta for the same three points; if the team's pessimistic values are "realistic bad case", PERT is fine; if they are "rarely worse", try triangular to see the spread.
- The script models task sums (effort). For schedule with parallel paths, use a scheduling tool or model each path and take the max per trial.

## Analogous
- Pick 1-3 completed projects similar in type and technology; scale by size drivers (screens, integrations, reports, roles, data entities).
- Adjust for differences (new technology +, experienced team -). Record the adjustment and reason.

## Bottom-up WBS checklist (non-build work juniors forget)
- Discovery and requirements, reviews and sign-off cycles
- Architecture/design, security review, data protection assessment
- Environments, CI/CD, test data
- Integration with each external system (each is its own task)
- Data migration: extract, cleanse, map, load, reconcile, rehearse
- Testing: unit, integration, system, performance, accessibility, UAT support, defect fixing
- Documentation, training material, training sessions
- Deployment, cut-over, rollback plan, hypercare
- Project management and BA effort across the whole duration (often 10-20% of total)

## T-shirt sizes
Agree the ranges per team (example only): XS 0.5-2 d, S 2-5 d, M 5-15 d, L 15-40 d, XL = must split.
Total range = (sum of minimums, sum of maximums); narrow it only after three-point estimating.

## Parametric (COCOMO II)
COCOMO II (published 2000, successor to COCOMO 81) estimates effort from size (e.g. thousands of lines of code or function points) with scale factors and effort multipliers. Use only as a cross-check and only when calibrated with your own historical data; don't present parametric output to clients as the estimate.

## Cone of uncertainty
- From Boehm's "funnel curve" (1981), named by McConnell. Early estimates can be off by about 4x either way (0.25x-4x).
- The cone only narrows when decisions remove variability (scope fixed, design chosen). Changing those decisions widens it again.
- Use it to set expectations: commit to a range at each gate, re-estimate at the next.
