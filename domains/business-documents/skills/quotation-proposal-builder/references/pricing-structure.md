# Pricing structure: options, discounts, deposits

These cover how to present the user's own prices. Never set or suggest real rates.

## Choosing the structure
| Use | When | Watch out for |
|---|---|---|
| Fixed price by line item | Scope can be counted (pages, screens, videos) | Unclear items. Move them to assumptions. |
| Tiers (Essential / Recommended / Complete) | The client is comparing vendors or the budget is unknown | Make the middle tier the one you want sold. Keep the tiers clearly different. |
| Time and materials (hours × rate, capped) | Discovery or R&D work where scope can't be counted | Always add a cap and a weekly hours report |
| Retainer or care plan (per month) | Ongoing support after the bug-fix window | Define the monthly hours and what rolls over |

## Tiers
- Use 3 tiers, never more. Each tier must be a complete outcome, not a crippled one.
- Build each tier as its own `selection.json` and run the script three times. Then make a short bulleted comparison: what each includes, its total, and its timeline.
- Put add-ons (extra pages, a care plan, rush delivery) in a separate "Optional" list with unit prices, so the client can add them without a requote.

## Discounts
- Give a reason every time ("bundle", "repeat client", "non-profit"). An unexplained discount anchors the next quote lower.
- A percent discount on the subtotal is easiest to audit. The script supports `percent` or a fixed `amount`.
- Prefer adding value (an extra round, a longer support window) over cutting the price for a hesitant client.

## Deposits and payment plans
- `advance` (100% up front) suits small jobs, new clients and cross-border clients.
- `split-50-50` is the default for short jobs.
- `milestone-40-30-30`, or a custom plan, suits jobs longer than about a month. Tie each stage to an approval event.
- `on-delivery` carries the highest risk for the seller. Use it only with established clients. Even then, keep the source files until payment.
- Custom plans: list `{label, percent}` stages that add up to 100. The script rejects any other total.

## Proposal (expert level) outline
1. Context and goal (the client's words, 3 lines)
2. What we'll deliver (bulleted scope)
3. Approach and timeline (milestones)
4. Why us (2–3 proof points or case-study slots, no invented results)
5. Investment (the quote from the script)
6. Terms (summary, plus the annex)
7. Next step (one action, with the validity date)
