# KPI dictionary (template)

One entry per KPI. If it isn't here, it doesn't go on the dashboard.

```yaml
- name: Net revenue
  question: How much did we actually earn from sales this period?
  formula: sum(order_line.amount_excl_tax) - sum(refund.amount_excl_tax)
  grain: order line, aggregated by order date (reporting time zone)
  filters: exclude test orders (tag=test), exclude internal staff orders
  time_zone: <reporting tz>
  currency: <code>; converted at <rule> if multi-currency
  source_of_truth: accounting system; shop export used for daily view
  owner: <role>
  target: <value or link to plan>
  comparison: vs target; vs same period last year
  refresh: daily 06:00
  known_differences: payments settle T+2; accounting books by invoice date
```

## Rules of thumb
- Name the grain. "Customers" — counted per order, per day, unique in period? Unique counts don't add across days.
- Ratios: define numerator and denominator separately; compute at the displayed grain.
- Exclusions written explicitly (test, internal, cancelled, fraud).
- One owner per KPI who settles disputes.
- Pair a goal metric with a guardrail (orders ↑ with refund rate, signups ↑ with activation).

## Common business KPI formulas (adapt definitions to the business)
| KPI | Formula | Trap |
|---|---|---|
| Conversion rate | orders ÷ sessions (same period, same filters) | mixing user- and session-based counts |
| Average order value | net revenue ÷ orders | including zero-value or refunded orders inconsistently |
| Gross margin % | (net revenue − cost of goods) ÷ net revenue | cost missing for some items → inflated margin |
| Repeat purchase rate | customers with ≥ 2 orders in window ÷ customers with ≥ 1 | window and identity (guest checkouts) |
| Churn (subscriptions) | customers lost in period ÷ customers at start | adding new customers to the denominator |
| Lead-to-customer | new customers from leads created in cohort ÷ leads in cohort | mixing cohort and calendar views |
| Days sales outstanding | receivables ÷ revenue × days in period | period choice changes it a lot |
| On-time delivery | orders delivered by promise date ÷ orders delivered | excluding undelivered late orders |

Finance KPIs are structure only; have the accountant confirm definitions.
