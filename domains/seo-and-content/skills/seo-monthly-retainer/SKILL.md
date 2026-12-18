---
name: seo-monthly-retainer
description: Runs an ongoing monthly SEO retainer for a website: sets the baseline, plans the monthly cadence of checks and work, keeps a change log with annotations, tracks Google algorithm updates on the Search Status Dashboard, and writes the monthly SEO report from Google Search Console and GA4 data. Use when the user asks for an "SEO retainer", "monthly SEO report", "SEO maintenance plan", "ongoing SEO", "what should I report to my client each month", "SEO KPIs", or wants to explain a traffic change month over month.
license: MIT
metadata:
  author: Fruit Labs
  domain: seo-and-content
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# SEO monthly retainer

Sets up and runs a repeatable monthly SEO service: a dated baseline, a fixed monthly checklist, a change log that explains every movement, and a one-page report that separates what we did, what happened, why we think it happened and what comes next. Numbers come straight from Google Search Console and GA4 with stated date ranges and comparison periods; algorithm updates are cross-checked against the Google Search Status Dashboard; nothing promises rankings.

## Intake
1. **Goal and conversions**: which business outcome counts (leads, sales, sign-ups) and is it tracked as a GA4 key event? Default: **organic sessions + key events from organic, plus Search Console clicks for non-brand queries**.
2. **Access**: Search Console (Full user) and GA4 (Viewer or Analyst) for the retainer account. Default: **request both before the baseline; no access, no report**.
3. **Scope of work per month**: hours or deliverables (technical fixes, content briefs, internal linking, reporting). Default: **20% monitoring/reporting, 80% improvements from the backlog**.
4. **Brand terms**: list of brand and product-name spellings. Default: **brand name, domain name and common misspellings, as a regex filter**.
5. **Reporting audience and date**: who reads it and when. Default: **client-ready, delivered by the 5th working day for the previous calendar month**.
6. **Comparison**: month over month, year over year, or both. Default: **both; YoY leads when the business is seasonal**.

## Output levels
- **quick**: monthly checklist run + 5-bullet status (issues found, work done, headline numbers).
- **standard** (default): full monthly report from `references/monthly-report-template.md`, change log updated, next month's plan.
- **detailed**: standard plus page-group and query-group analysis (brand/non-brand, template, topic), CTR vs position review, content decay list.
- **expert**: detailed plus forecast vs actual, test results (title tests, internal link tests with control groups), Search Console bulk export/BigQuery or API pulls, quarterly strategy review.
- Audience: **beginner** explains metrics (impression, average position, key event); **pro** shows tables and deltas only; **client-ready** opens with three sentences in plain language and a traffic-light status.

## Workflow
### Month 0: onboarding and baseline (once)
1. Verify access; prefer a Search Console **Domain property**. Confirm GA4 key events fire (DebugView or Realtime) and organic traffic isn't misattributed (check for self-referrals and payment gateways in referral exclusions / unwanted referrals).
2. Run a full audit with the `web-seo-audit` skill; its fix list becomes the backlog.
3. Record the baseline in `baseline-<yyyy-mm>.md` (template in `references/baseline-and-change-log.md`): last 3 and 12 months of clicks, impressions, CTR, average position (total, brand, non-brand), indexed page count, CWV good-URL share, organic sessions and key events, top 20 pages and queries, rankings for an agreed tracked set if a rank tool is used.
4. Agree KPIs and what "good" looks like for the quarter, in writing. Use directional targets (e.g. "grow non-brand clicks to category pages") over invented percentages.
5. Create `change-log.csv` and start logging everything that touches the site, including client-side changes you didn't make.

### Every month
1. **Week 1: report.** Pull data for the closed calendar month (Search Console data lags ~2 days; pull on or after the 3rd). Compare MoM and YoY. Fill the report template.
2. **Explain movements before presenting them.** For every KPI moving more than normal variation: check the change log, Search Status Dashboard (core/spam updates and incidents with start/end dates), seasonality (YoY), tracking changes, and Search Console Page indexing. Write the cause as "confirmed", "likely" or "unknown".
3. **Health checks** (`references/monthly-checklist.md`): manual actions, security issues, Page indexing changes, sitemap status, CWV, 404/5xx spikes, robots.txt and noindex regressions on key templates, expiring domains/certs.
4. **Weeks 2–4: improve.** Work the backlog by priority: technical fixes, content refreshes for decaying pages, new content briefs, internal links, structured data on supported types.
5. **Log every change** the day it ships: date, URL(s)/template, what changed, why, expected effect, review date. Add matching annotations in GA4 (and Search Console if your account has annotations; otherwise the change log is the record).
6. **Review past changes** whose review date has arrived: did the expected effect happen? Record outcome in the log.
7. **Plan next month**: 3–5 items with owner and expected effect, agreed with the client.

### Quarterly
Re-run the audit at quick level, refresh the baseline, retire KPIs that no longer matter, and review the AI-search picture (see `llms-txt-ai-search-visibility`).

## Quality bar
- [ ] Every number states source (Search Console / GA4), property, date range, comparison range and filters (e.g. "Web search, non-brand regex").
- [ ] Search Console and GA4 numbers are never added together or presented as the same metric (clicks ≠ sessions).
- [ ] Brand and non-brand split is shown; non-brand drives the SEO narrative.
- [ ] Every significant movement has a cause labelled confirmed / likely / unknown with the evidence.
- [ ] Algorithm updates are cited from the Google Search Status Dashboard with dates, not from rumour.
- [ ] Change log is complete for the month; each entry has a review date.
- [ ] Report fits one page before appendices; plain language for client-ready.
- [ ] No ranking guarantees, no tactics against Google spam policies (link schemes, scaled low-value content, cloaking).
- [ ] Personal data is not exported into reports (aggregate data only; GA4 data retention and consent settings respected).

## Common mistakes
- **Reporting average position as "rankings went down".** Average position drops when you start ranking for many new, deeper queries. Fix: read position with impressions and by query group; use a fixed tracked set for rank claims.
- **MoM panic in seasonal businesses.** December vs November says little for a garden centre. Fix: lead with YoY, and same-weekday alignment for short ranges.
- **Blaming the algorithm by default.** Most drops are site-side (release, tracking, noindex, redirect). Fix: change log and Page indexing first, dashboard second.
- **Consent banner changes read as traffic loss.** GA4 sessions fall when consent mode or banners change while Search Console clicks stay flat. Fix: compare GSC clicks to GA4 organic sessions; annotate consent changes.
- **Using Search Console query totals as complete.** Anonymised queries are filtered out of query-level data, so query rows don't add up to totals. Fix: say so in the report; use page-level totals for traffic.
- **No baseline.** Without month 0, every win is arguable. Fix: freeze the baseline before any change ships.
- **Reports that list activity, not outcomes.** "Wrote 4 blog posts" means nothing. Fix: show what each piece of work was meant to change and whether it did.
- **Changing many things at once on one template.** You can't attribute the result. Fix: stagger changes or keep a control group of pages.

## Verify before done
1. Re-pull two headline numbers (clicks, key events) from the source UI and confirm they match the report.
2. Check every date range and comparison label in the report.
3. Confirm each "confirmed" cause has evidence attached (change log row, dashboard incident link, screenshot).
4. Confirm the change log has this month's entries and past entries due for review have outcomes.
5. Proofread against the intake: KPIs match what was agreed, audience level is right, delivery date met.

## Handover
- `seo-report-<yyyy-mm>.md` (or PDF/slides) from the template.
- Updated `change-log.csv` and `backlog.csv`.
- `baseline-<yyyy-mm>.md` (month 0 and each quarterly refresh).
- Next month's plan (3–5 items) agreed in writing.

## Examples
1. "Set up a monthly SEO retainer for my client's e-commerce site; we have GSC and GA4." → Month-0 plan: access checks, baseline doc, KPI proposal, change log, first 3 months of backlog.
2. "Write the November SEO report. Exports attached." → One-page client-ready report with MoM/YoY, brand/non-brand split, explained movements, work done, next month's plan.
3. "Organic traffic dropped 25% last week; was it the core update?" → Diagnosis using change log, Search Status Dashboard dates, Page indexing, GA4 vs GSC comparison, with a confirmed/likely/unknown verdict.
4. "What KPIs should a small law firm track for SEO each month?" → KPI set tied to leads, brand/non-brand split, local signals, with definitions for a beginner audience.

## References
- `references/monthly-checklist.md`: the monthly health-check list; use every month.
- `references/monthly-report-template.md`: report skeleton and metric definitions; use in week 1.
- `references/baseline-and-change-log.md`: baseline template and change-log CSV format; use at month 0 and daily.
- `references/sources.md`: official sources; check when quoting data behaviour or update dates.
