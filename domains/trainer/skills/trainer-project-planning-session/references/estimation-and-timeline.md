# Estimation and timeline

## Three-point estimation

For each task, collect:
- **O (optimistic):** everything goes right; you'd hit it maybe 1 time in 10–20
- **M (most likely):** the normal case
- **P (pessimistic):** realistic bad case (not the apocalypse): unclear requirements, one rework loop, a flaky API

Formulas:
- PERT (beta) expected: **E = (O + 4M + P) / 6**
- Standard deviation per task: **SD = (P − O) / 6**
- Triangular mean (alternative, more cautious when P is long-tailed): **E = (O + M + P) / 3**
- Project expected: **ΣE**
- Project SD: **√(Σ SD²)** (only valid if tasks are independent)

Confidence (normal approximation; it needs roughly 20–30 tasks to be reasonable):

| Commit level | z (one-sided) | Use for |
|---|---|---|
| P50 | 0 | Internal planning only: a coin-flip |
| P80 | 0.84 | Default for client quotes |
| P90 | 1.28 | Fixed-price or penalty contracts |
| P95 | 1.645 | High-stakes dates |

Commitment = ΣE + z × SD. Contingency = commitment − ΣE.

The script `scripts/pert_estimate.py` does all of this and prints per-phase and per-MoSCoW subtotals.

## Contingency vs. risk reserve

- **Contingency** (from PERT) covers normal variation in the tasks you listed.
- **Risk reserve** covers named risks that hit many tasks at once: slow approvals, scope ambiguity, new technology, a third-party dependency. RSS maths understates these because they are correlated. Add 10–20 % (`--reserve-pct`) and list the risks it covers in the plan.
- **Could-have scope** is the third buffer. Drop Could items before you touch the date.

Show all three separately in the plan. Hiding buffers inside tasks makes them disappear under pressure.

## Overheads people forget

| Line | Typical allowance (check against your own history) |
|---|---|
| Project management, meetings, status | ~10–15 % of build effort |
| QA and testing | Estimate explicitly per feature, or ~20–30 % of build |
| Client UAT fixes | A separate task, based on review rounds |
| Deployment, environments, accounts | Explicit tasks |
| Handover docs and training | Explicit tasks; link to `trainer-one-to-one-training` |
| Content entry / asset prep | Explicit, and say who owns it |

These percentages are rules of thumb, not standards. Replace them with your own logged actuals as soon as you have 3+ projects.

## From hours to calendar

```
productive hours per person per week: 20–30 (default 25)
build weeks = plan hours ÷ (people × productive hours)
calendar weeks = build weeks + review buffers + project buffer + holidays
```

- Add a **review buffer** after each client approval point: 2–5 working days, depending on how fast the client replied in the consultation.
- Add a **project buffer** before launch: about 10–15 % of the calendar.
- Parallel work doesn't scale linearly. Two people rarely halve the time on a small project.

## Milestones

Each milestone ends in something the client can see and approve:

| Milestone | Evidence | Approval |
|---|---|---|
| M1 Discovery done | Signed plan + requirements | Client signs plan |
| M2 Design approved | Clickable prototype / style frames | Written OK |
| M3 Beta | Working build on staging | Review notes |
| M4 UAT complete | Test log, all Must AC pass | Written OK |
| M5 Launch | Live URL / store release / delivered masters | Handover signed |

## Calibration (expert level)

Keep a log of `task, O, M, P, actual`. After each project:
- ratio = actual ÷ E per task type; if the median ratio is > 1.15, your M values are optimistic. Widen P or raise M for that task type.
- Track how often actuals exceed P. More than ~10 % of tasks means your P is not pessimistic enough.

## Re-planning triggers

Re-run the estimate when: scope changes, the Must list grows, an actual exceeds its P, or the client misses a review window. Send a change note with hours and days before the work starts.
