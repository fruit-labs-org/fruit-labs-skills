# Options analysis: weighted scoring

## Steps
1. Eliminate options that fail a hard constraint (must-meet criteria are pass/fail, not weighted).
2. Choose 5-8 criteria that differ between options. Typical: closes Must gaps, total cost of ownership (relative), time to value, delivery risk, user adoption, fit with architecture, vendor/partner viability, flexibility for future needs.
3. Agree weights (sum 100) with the decision owner **before** scoring. Methods: 100-point allocation, or pairwise comparison for contested weights.
4. Write anchors for 1, 3, 5 on every criterion so scores are comparable.
5. Score with 2-4 stakeholders; record reasons and dissent.
6. Weighted total = sum(weight x score). Max = 500 when scores are 1-5 and weights sum to 100.
7. Sensitivity: +/-10 points on each of the top 3 weights; swap the closest scores; report whether the winner changes.

## Anchor example
| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Closes Must gaps | < 60% of Musts | 80% of Musts, rest with workaround | 100% of Musts |
| Time to value | > 12 months | 6 months | < 3 months |
| Delivery risk | New tech, no reference, many integrations | Some unknowns, references exist | Proven, few integrations |

## Matrix
| Criterion | Weight | Do nothing | Option A | Option B | Option C |
|---|---|---|---|---|---|
| Closes Must gaps | 30 | 1 (30) | 4 (120) | 5 (150) | 3 (90) |
| Time to value | 20 | 5 (100) | 3 (60) | 2 (40) | 4 (80) |
| Delivery risk | 20 | 5 (100) | 3 (60) | 2 (40) | 4 (80) |
| User adoption | 15 | 2 (30) | 4 (60) | 4 (60) | 3 (45) |
| Architecture fit | 15 | 3 (45) | 4 (60) | 3 (45) | 3 (45) |
| **Total** | 100 | 305 | 360 | 335 | 340 |
(Illustrative numbers only.) Note how "do nothing" scores well on time and risk; that is why the gap criterion must carry enough weight.

## Quick recompute
```
python3 -c "w=[30,20,20,15,15]; s=[4,3,3,4,4]; print(sum(w), sum(a*b for a,b in zip(w,s)))"
```

## Recommendation one-pager
```
Decision needed: <what> by <date> from <role>
Recommendation: <option>
Why (evidence):
- ...
Conditions:
- ...
Risks and mitigations:
- ...
Not chosen and why:
- Option X: ...
Sensitivity: winner stable | close call hinging on <criterion>
Next step after approval: <estimate / procurement / PoC> (review gate)
```
