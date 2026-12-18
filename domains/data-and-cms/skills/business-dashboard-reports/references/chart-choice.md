# Chart choice and layout

## Question → chart
| Question | Use | Avoid |
|---|---|---|
| How is it trending? | line (time on x), with target/previous period as a second line | bars for long series, dual y-axes |
| Which category is biggest? | horizontal bar, sorted descending | pie with > 3 slices, unsorted bars |
| Part of a whole (2–3 parts) | single stacked bar or donut with labels | 3D anything, many-slice pies |
| Part of whole over time | stacked area/100 % bars with ≤ 4 series | 8-colour stacks |
| Distribution | histogram or box plot | averages alone |
| Relationship of two measures | scatter | two lines on two axes |
| Exact values to look up | table with conditional formatting, sorted | charts with every label |
| Single KPI | number + delta vs comparison + sparkline | gauges/speedometers |
| Geography | filled map only if location matters to the decision; otherwise bar by region | bubble maps of 5 regions |

## Layout
- Summary page: 5–9 tiles; top-left = most important KPI; read order left→right, top→bottom.
- Same filters for all tiles on a page; show which filters are active.
- Consistent colours: one colour per series across pages; a single accent for "attention".
- Bars start at zero; lines may not, but label the axis.
- Title states the takeaway or the question ("Net revenue vs target, last 12 months"), not just the metric name.
- Show "last refreshed" and the reporting time zone.

## Accessibility (WCAG 2.2)
- 1.4.1 Use of Color: don't rely on red/green alone; add labels, icons or patterns.
- 1.4.3 Contrast (Minimum): text ≥ 4.5:1 (≥ 3:1 for large text).
- 1.4.11 Non-text Contrast: chart marks and key UI parts ≥ 3:1 against adjacent colours.
- Provide a table view or export for screen-reader users when the tool supports it.

## Sanity checks before sharing
- Totals on the summary equal the sum of the breakdown (or explain "other"/unassigned).
- Last period complete? If not, mark it.
- Sorted bars, readable labels, no truncated category names on the main view.
