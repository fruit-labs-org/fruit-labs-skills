---
name: social-analytics-report
description: Builds a monthly social media analytics report from Instagram, YouTube, LinkedIn and Facebook exports, with correct current metric definitions (for example Instagram "views" replacing impressions and plays), month-over-month comparison, top and bottom posts, and three concrete actions. Use when the user asks for a social media report, monthly analytics, insights summary, performance review, "how did our posts do", engagement rate, or a client report deck from platform data.
license: MIT
metadata:
  author: Fruit Labs
  domain: social-media-manager
  level: starter
  version: 1.0.1
  last_verified: 2026-12-18
---

# Monthly social analytics report

You get a short, honest report: headline numbers with month-over-month change, what worked and what didn't (with the posts that prove it), and three actions for next month. Every number comes from a platform export or screenshot that is named in the appendix; every metric uses the platform's current definition. The standard: a client can read the first page in two minutes and trust every figure.

## Intake
1. **Which platforms and accounts, and what period?** Default: last full calendar month, all active platforms.
2. **What data do you have?** CSV exports, screenshots or API access. Default: ask for native exports (Instagram/Facebook via Meta Business Suite Insights export; YouTube Studio Advanced mode export; LinkedIn page analytics export).
3. **Goal and KPIs for the month?** Default: take them from the month's content plan (`social-content-calendar`).
4. **Paid activity in the period?** Default: ask; separate paid from organic or say clearly that they are mixed.
5. **Audience?** Default: `client-ready`.

## Output levels
- `quick`: 5 headline numbers with MoM change + top 3 posts + 3 actions.
- `standard` (default): quick + per-platform section, top/bottom 3 posts with why, audience snapshot, CSV of the cleaned data.
- `detailed`: standard + format/pillar/hook-type breakdown, posting-time analysis, follower quality notes.
- `expert`: detailed + statistical caution notes (small samples), cohort view of the last 3 months, a test plan with hypotheses.
- Audience: `beginner` defines every metric inline; `pro` is numbers and actions; `client-ready` is a clean doc with a one-page summary first.

## Workflow
1. **Collect exports** into `data/<platform>_<YYYY-MM>.csv`. Never retype numbers by hand from screenshots if an export exists. Note export date and time zone.
2. **Normalise** into one table `posts_<YYYY-MM>.csv`: `platform,post_id,date,format,pillar,hook_type,views,reach,likes,comments,shares,saves,watch_time_s,avg_view_duration_s,link_clicks,follows`. Leave a cell empty when the platform doesn't report it; never fill with 0.
3. **Use current definitions** (see `references/metric-definitions.md`):
   - Instagram **Views** replaced Impressions and Plays: it counts every time content is played or displayed, including repeats. Do not compare Views against older Impressions as if they were the same metric.
   - **Reach** is unique accounts; Views ≥ Reach.
   - YouTube Shorts views and watch time are counted differently from long-form; report Shorts separately.
4. **Compute** per platform: total views, reach, interactions (likes + comments + shares + saves), engagement rate, follower change, and for video: average view duration and completion where reported.
   - Engagement rate: state the formula you used, e.g. `interactions / reach` per post, then the median across posts. Medians resist one viral outlier.
5. **Rank** posts by a goal-relevant metric (views for reach goals, saves + shares for value, link clicks for traffic). Show top 3 and bottom 3 with the hook, format and length.
6. **Explain with evidence**, not guesses: "Reels under 20 s with a result-first hook had a median 2.1x views of others (n=6 vs 9)". Always state n.
7. **Three actions** for next month: keep, stop, test. Each one specific enough to put in the calendar.
8. **Chart** only what supports a decision: one MoM bar chart, one format comparison. Label axes and units.
9. **Write** `report_<YYYY-MM>.md` (or doc/PDF): page 1 summary, then sections per platform, then appendix (data sources, definitions, caveats).

## Quality bar
- [ ] Every number traces to a named export file or screenshot in the appendix.
- [ ] Metric names match the platform's current names (Views, Reach, Watch time, Average view duration, Impressions click-through rate for YouTube).
- [ ] Engagement-rate formula stated once and used consistently.
- [ ] Paid and organic separated, or the mix stated.
- [ ] MoM comparisons use the same metric definition in both months (flag where a platform changed definitions).
- [ ] Sample size (n) shown for every "X works better" claim.
- [ ] Exactly 3 actions, each schedulable.
- [ ] Page 1 readable in two minutes: ≤ 5 numbers, ≤ 3 actions.
- [ ] No personal data of followers in the report (no usernames of commenters unless public and needed).

## Common mistakes
- **Comparing Views with old Impressions.** Views include replays and are usually higher; a "jump" can be a definition change. Flag it.
- **Averages driven by one viral post.** Use the median, and report the outlier separately.
- **Calling 3 posts a trend.** With n < 5 per group, say "early signal".
- **Mixing time zones.** Exports may be in the account's zone or UTC; posting-time analysis is wrong if mixed.
- **Vanity-only reports.** Likes up, enquiries down is not a success. Tie back to the month's goal.
- **Zero vs missing.** A blank (metric not reported) is not 0; zeros drag averages down.
- **Recommending "post more".** Recommend a specific format/hook/length change with evidence.

## Verify before done
1. Recompute headline totals from the normalised CSV with a script and show the output next to the report numbers:
   `python3 -c "import csv,statistics as s;r=[x for x in csv.DictReader(open('posts_2027-01.csv')) if x['platform']=='instagram'];v=[int(x['views']) for x in r if x['views']];print(len(r),sum(v),s.median(v))"`
2. Spot-check 3 posts against the platform UI or the raw export.
3. Confirm every chart's numbers match the table.
4. Read page 1 against the month's goals from intake.

## Handover
- `report_<YYYY-MM>.md` (or PDF/doc): summary, per-platform sections, actions, appendix.
- `posts_<YYYY-MM>.csv`: the cleaned, normalised data.
- Charts as PNG/SVG if made.
- A list of data gaps (missing exports, unreported metrics).

## Examples
1. "Here are the Instagram and YouTube exports for November. Make the monthly client report." → standard report, top/bottom posts, 3 actions, cleaned CSV.
2. "Why did our reels do worse this month?" → detailed format/hook/length breakdown with n, definition-change check, 3 actions.
3. "Quick numbers for LinkedIn only, last 30 days." → quick level, 5 numbers, top 3 posts.
4. "Quarterly review of all platforms for the board." → expert level, 3-month cohort view, caveats on small samples.

## References
- `references/metric-definitions.md`: current metric names and definitions per platform; read before computing anything.
- `references/sources.md`: sources.
