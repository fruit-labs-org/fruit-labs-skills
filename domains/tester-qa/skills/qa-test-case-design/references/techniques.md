# Test design techniques, worked

Coverage formulas follow ISTQB CTFL v4.0 and ISO/IEC/IEEE 29119-4.

## Equivalence partitioning (EP)
Rule: "Quantity 1–10 per order; integer."
| Class | Example | Valid? |
|---|---|---|
| 1–10 | 5 | valid |
| < 1 | 0 | invalid |
| > 10 | 11 | invalid |
| non-integer | 2.5 | invalid |
| empty | "" | invalid |
| non-numeric | "abc" | invalid |
Coverage = classes exercised / classes identified. Each invalid class gets its own case.

## Boundary value analysis (BVA)
2-value BVA: for range 1–10 test 0, 1, 10, 11. 3-value BVA: 0, 1, 2, 9, 10, 11. Use 3-value where off-by-one is costly (money, limits, quotas).
Other boundaries juniors forget: string length (max and max+1 characters, multi-byte characters), file size (exactly the limit), dates (end of month, 29 Feb, DST switch), time-outs (just before/after), pagination (page size, page size + 1 items), currency rounding (0.005).

## Decision table
Conditions: member? (Y/N), order ≥ 100? (Y/N), coupon? (Y/N). 2³ = 8 rules.
| Rule | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Member | Y | Y | Y | Y | N | N | N | N |
| ≥ 100 | Y | Y | N | N | Y | Y | N | N |
| Coupon | Y | N | Y | N | Y | N | Y | N |
| 10% member discount | Y* | Y | Y* | Y | – | – | – | – |
| Coupon applied | N* | – | N* | – | Y | – | Y | – |
| Free shipping | Y | Y | N | N | Y | Y | N | N |
*Coupons don't stack: member discount wins (confirm with the product owner; this is exactly the kind of question the table exposes).
Coverage = rules exercised / feasible rules. Collapse only when a condition truly doesn't matter for that rule.

## State transition
Order: Draft → Placed → Paid → Shipped → Delivered; Placed/Paid → Cancelled; Paid → Refunded.
- 0-switch coverage: every valid transition once.
- Invalid transitions: e.g. Ship from Draft, Refund from Placed, Cancel after Shipped: expect a clear rejection and no state change.
- State table (states × events) shows the invalid pairs; test the risky ones.
Coverage = transitions exercised / valid transitions.

## Pairwise (all-pairs)
Parameters: browser (4) × OS (4) × role (3) × locale (2) = 96 combinations. All-pairs typically needs ~16. Steps:
1. Remove impossible pairs first (Safari on Windows, Edge on iOS as a distinct engine).
2. Generate pairs with a tool such as Microsoft PICT (open source) or by hand for small sets.
3. Add explicit cases for known risky triples (e.g. admin + RTL locale + Safari).
Evidence: most configuration defects are triggered by single values or pairs, which is why pairwise is the default.

## Error guessing
Experience-based, after the formal techniques. Use `error-guessing-checklist.md` as the prompt list and add the product's own history (past bugs, support tickets).

## Exploratory testing (complements scripted cases)
Charter: "Explore <area> with <resources> to discover <information>", time-box 60–90 min, notes + bugs + questions as output.
