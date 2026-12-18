# SEO audit report template

```markdown
# SEO audit: <domain>
Date: <yyyy-mm-dd> · Scope: <whole site | section> · Data range: <dates> · Prepared by: <team>

## 1. Summary (one page)
- Health in one sentence: <e.g. "Indexing is the bottleneck: 38% of product URLs are not indexed because of conflicting canonicals.">
- Top 3 problems and their business impact (pages/traffic affected, not jargon).
- What we fix first and when (P1 list with dates).
- What we are NOT recommending and why (e.g. FAQ markup: no longer shown in Google).

## 2. Context
- Trigger (routine / drop / migration / launch), key dates, Search Status Dashboard incidents in range.
- Data sources and limits (no log files, low-traffic URLs lack field CWV, etc.).

## 3. Findings by area
For each finding:
### <ID> <short title>  ·  P<1-3>  ·  Owner: <content|template|server>  ·  Effort: <S|M|L>
- What: <one line>
- Evidence: <export row / screenshot ref / HTML line / field value + date>
- Example URLs: <3-5>
- Impact: <why it matters, how many URLs>
- Fix: <exact change>
- Success metric: <how and when we check>

Areas in order: Indexing & crawl · Canonicals & duplicates · International · Core Web Vitals · Structured data · On-page · Internal links · Content & policy

## 4. Roadmap
| Weeks | Items | Owner |
|---|---|---|
| 0-2 | P1 ... | |
| 3-8 | P2 ... | |
| Backlog | P3 ... | |

## 5. Measurement
- Baseline numbers (clicks, impressions, indexed pages, CWV good-URL share) with date.
- Re-check date and which Search Console validations were started.

## Appendix
- Full checklist results, checker output, glossary (beginner audience).
```
