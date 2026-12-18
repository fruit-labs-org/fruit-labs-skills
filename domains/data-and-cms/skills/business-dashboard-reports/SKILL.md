---
name: business-dashboard-reports
description: Designs and builds business dashboards and recurring reports in Looker Studio, Power BI or Metabase, starting from written KPI definitions (formula, grain, filters, owner, target), choosing the right chart for each question, setting data freshness and caching, and locking down access with row-level security and least-privilege sharing. Use when the user asks for "a dashboard", "KPI report", "sales/marketing/ops report", "Looker Studio", "Power BI report", "Metabase dashboard", "monthly management report", "why don't the numbers match" or "what metrics should we track".
license: MIT
metadata:
  author: Fruit Labs
  domain: data-and-cms
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Business dashboards and reports

You get a dashboard people trust: every number traces to a written KPI definition, the first screen answers the top 3–5 questions in under 10 seconds, charts are chosen for the comparison being made, freshness is stated on the page, and each viewer sees only the rows they're allowed to. The bar: two people asking "what was revenue last month?" get the same number from the dashboard and the finance system, or a documented reason why not.

## Intake
1. **Who decides what with it, and how often?** Default: one primary audience (e.g. owner/manager), weekly review.
2. **Top questions (3–5)?** Default: "Are we on target? What changed? Where? Why?" for the main KPI.
3. **Data sources and system of record per number?** Default: finance/accounting for money, the CRM/shop for pipeline/orders, analytics for traffic.
4. **Tool?** Default: Looker Studio if the data is in Google (Sheets, BigQuery, GA4) and sharing is light; Power BI if Microsoft 365 and row-level security or heavy modelling; Metabase if the data is in a SQL database and the team writes SQL (self-hosted or cloud).
5. **Who may see what?** Default: viewers only, filtered to their region/team where needed; no public links for business data.
6. **Freshness needed?** Default: daily for management reports; hourly only when someone acts within the hour.

## Output levels
- **quick**: KPI list with definitions + a one-page dashboard wireframe.
- **standard** (default): KPI dictionary, data model/source queries, built dashboard (1 summary page + up to 3 drill pages), freshness and access configured, reconciliation of headline numbers.
- **detailed**: standard + scheduled email/PDF report, alert thresholds, row-level security tested per role, documentation for editors.
- **expert**: detailed + modelled layer in SQL/semantic model (one definition reused), data tests on source tables, usage review after 30 days to cut unused tiles.
- **Audience switch**: `beginner` explains what each chart shows; `pro` gets the model, DAX/SQL and settings; `client-ready` gets annotated screenshots and a "how to read this" panel.

## Workflow
1. **Write the KPI dictionary first** (`references/kpi-definition-template.md`): name, question it answers, exact formula, grain, filters/exclusions (refunds, test orders, internal traffic), time zone, source of truth, owner, target, update frequency. Get sign-off. Most "the numbers don't match" fights are definition fights.
2. **Model the data once.** Prefer a clean table/view per subject (orders, customers, sessions) at a known grain over calculations scattered in chart widgets. SQL views (Metabase/Looker Studio via BigQuery/Postgres), Power Query + star schema (Power BI). Keep money as exact decimal types.
3. **Wireframe**: top row = headline KPIs with comparison (vs target, vs previous period); second row = trend; then breakdowns; details last. Filters (date, region) at the top, applied consistently.
4. **Choose charts** with `references/chart-choice.md`: line for trends over time, bar (sorted) for comparing categories, stacked bars only for 2–3 parts, tables for exact lookups, avoid pies with > 3 slices, gauges and 3D.
5. **Build** in the chosen tool (`references/tool-notes.md`): set data freshness/caching, date ranges default to complete periods, label units and time zone.
6. **Reconcile** headline numbers to the system of record for 2–3 past periods; document any accepted difference (e.g. analytics vs orders).
7. **Secure**: share with named people/groups; Power BI RLS roles with `USERPRINCIPALNAME()` and a user-mapping table; Metabase permissions by group; Looker Studio data source credentials (owner's vs viewer's) chosen deliberately.
8. **Test as each role**, then hand over with a "last refreshed" indicator and a definitions page.

## Quality bar
- [ ] Every tile maps to a KPI dictionary entry with formula, grain, filters, source and owner.
- [ ] Headline numbers reconcile to the system of record for ≥ 2 past periods (or documented difference).
- [ ] Each KPI shows a comparison (target or previous period); no lone numbers.
- [ ] Charts match the question (trend=line, compare=sorted bar, part-to-whole ≤ 3 parts); axes start at zero for bars; units and currency labelled.
- [ ] Colour is not the only carrier of meaning; text contrast ≥ 4.5:1 and non-text (chart marks) ≥ 3:1 (WCAG 2.2 SC 1.4.1, 1.4.3, 1.4.11).
- [ ] Data freshness set deliberately and "last refreshed" visible.
- [ ] Default date range = last complete period (no half-month dips).
- [ ] Access: no public/"anyone with link" sharing of business data; least privilege; RLS tested as a real viewer.
- [ ] Power BI: people who must be filtered hold only the Viewer workspace role (RLS doesn't apply to Admin/Member/Contributor).
- [ ] Loads in a few seconds on the summary page; heavy tables moved to drill pages.

## Common mistakes
- **Building charts before definitions.** "Revenue" means gross in one tile and net of refunds in another. Fix: KPI dictionary, one modelled definition.
- **Averaging averages / summing ratios.** Conversion rate by day averaged ≠ monthly rate. Fix: compute ratios from summed numerator and denominator at the displayed grain.
- **Time zone drift.** Shop in one zone, warehouse UTC: day totals disagree. Fix: one reporting time zone, stated.
- **Partial current period compared with full previous.** Fix: complete periods or period-to-date vs same period-to-date.
- **Too many tiles.** Fix: 5–9 on the summary page; everything else on drill pages or cut after usage review.
- **Power BI RLS "doesn't work".** The tester is a workspace Member, or uses Test as role for B2B guests (it uses your identity). Fix: Viewer role, test with a real viewer account.
- **Looker Studio with owner's credentials shared widely.** Anyone with view access sees all rows the owner can see. Fix: viewer's credentials or filtered sources per audience.
- **Refreshing a Google Sheet source and expecting instant updates.** Looker Studio caches (Sheets default 15 min). Fix: set freshness, tell users, or use Refresh data.

## Verify before done
1. Show the KPI dictionary with sign-off.
2. Show the reconciliation table (dashboard vs source, 2–3 periods).
3. Show screenshots of the summary page and one view per role (RLS/permissions test).
4. State freshness settings and where "last refreshed" appears.

## Handover
- Dashboard link(s) and the access list (people/groups, role).
- KPI dictionary, data model/queries, refresh/caching settings.
- "How to read this" note, owner for each KPI, change-request process.
- Scheduled report settings (recipients by role, not personal addresses in docs).

## Examples
1. "Build a weekly sales dashboard for our shop in Looker Studio from Google Sheets." → KPI dictionary, cleaned Sheet tab as source, summary + product + channel pages, freshness 1 h, shared to named viewers.
2. "Our Power BI report shows regional managers everyone's data." → RLS role with `USERPRINCIPALNAME()` + mapping table, workspace roles fixed to Viewer, tested as a manager.
3. "We have Postgres; give the team a Metabase dashboard of orders and churn." → SQL views at order/customer grain, questions, dashboard with filters, group permissions, caching policy.
4. "Finance and marketing disagree on last month's revenue." → definition comparison, reconciliation of both numbers to source, single agreed definition.

## References
- `references/kpi-definition-template.md`: KPI dictionary template and common KPI formulas. Read at step 1.
- `references/chart-choice.md`: question → chart guide, layout and accessibility rules. Read at steps 3–4.
- `references/tool-notes.md`: Looker Studio, Power BI and Metabase settings for freshness, caching and access. Read at steps 5–7.
- `references/sources.md`: official docs.
