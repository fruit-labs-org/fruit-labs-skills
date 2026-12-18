# Monthly SEO report template

```markdown
# SEO report: <site> · <Month YYYY>
Data: Search Console (<property>, Web search) and GA4 (<property>), <yyyy-mm-01> to <yyyy-mm-dd>.
Compared with: previous month and same month last year. Brand filter: <regex>.

## Status: 🟢 / 🟡 / 🔴
Three sentences: what happened, why, what we do next.

## Headline numbers
| Metric | This month | MoM | YoY |
|---|---|---|---|
| Non-brand clicks (GSC) | | | |
| Brand clicks (GSC) | | | |
| Impressions (GSC) | | | |
| Organic sessions (GA4) | | | |
| Key events from organic (GA4) | | | |
| Indexed pages (GSC Page indexing) | | | |
| CWV good URLs, mobile (GSC) | | | |

## What moved and why
| Movement | Cause | Confidence | Evidence |
|---|---|---|---|
| <e.g. +18% clicks on /guides/> | <refreshed 6 guides on <date>> | confirmed / likely / unknown | <change-log id, screenshot> |

Algorithm updates this month (Search Status Dashboard): <name, start-end dates, observed effect or "no clear effect">.

## Work done
- <change> → <expected effect> → <result so far / review date>

## Issues found
- <issue, severity, fix planned>

## Next month
1. <item> · owner · expected effect

## Appendix
Top pages and queries tables, checklist results, definitions.
```

## Metric definitions (for beginner audiences)
- **Impression**: a link to the site appeared in a search result the user could see (rules differ by feature).
- **Click**: a click from Google Search to the site. Not the same as a GA4 session (bots filtered, consent, multiple clicks per session).
- **CTR**: clicks ÷ impressions.
- **Average position**: average of the topmost position the site held per impression. Falls when the site starts appearing for more, deeper queries.
- **Key event**: a GA4 event marked as important (formerly "conversion" in GA4 UI).
- **Brand / non-brand**: queries containing the brand name vs everything else. Non-brand growth is what SEO work mostly drives.

## Writing rules
- Lead with outcome, not activity.
- Use the same rounding everywhere (whole numbers for counts, one decimal for %).
- Show small numbers as counts, not percentages ("3 → 6 leads", not "+100%").
- Never claim a cause without evidence; "unknown" is an acceptable answer.
