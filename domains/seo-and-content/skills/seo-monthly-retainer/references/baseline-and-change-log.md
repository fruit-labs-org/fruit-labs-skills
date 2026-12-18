# Baseline and change log

## Baseline document (`baseline-<yyyy-mm>.md`)
```markdown
# SEO baseline: <site> · frozen <yyyy-mm-dd>
Properties: GSC <Domain property>, GA4 <property id placeholder>
Brand regex: <(brand|brnad|brand-name)>

## Traffic (last 3 months / last 12 months)
| | 3 mo | 12 mo |
|---|---|---|
| GSC clicks total / brand / non-brand | | |
| GSC impressions | | |
| GSC CTR / avg position | | |
| GA4 organic sessions / key events | | |

## Index and health
- Indexed pages: <n>  · Not indexed by reason: <top 5 with counts>
- CWV good URLs mobile / desktop: <%> / <%>
- Manual actions / security issues: <none>
- Sitemaps: <list, submitted vs indexed>

## Top 20 pages and queries (clicks, 3 months)
<table>

## Tracked query set (if a rank tool is used)
<query, URL, position, date>

## Known limits
<e.g. GA4 consent mode since <date>; GSC property created <date>; tracking gaps>
```

## Change log (`change-log.csv`)
Columns:
```
id,date_shipped,scope,urls_or_template,change,why,expected_effect,owner,review_date,outcome,evidence
```
Example rows:
```
CL-001,2026-01-12,template,/product/*,"Title template: '<Product> | <Category> | <brand>' to '<Product>: <key attribute> | <brand>'",CTR below position benchmark,"+CTR on product pages, same position band",dev,2026-02-23,,
CL-002,2026-01-15,site,robots.txt,"Removed Disallow: /assets/js/",Googlebot couldn't render product grid,Rendered HTML shows products in URL Inspection,dev,2026-01-22,"Confirmed in URL Inspection 2026-01-16",screenshot-cl-002.png
CL-003,2026-01-20,external,n/a,"Client launched new consent banner",n/a (logged for attribution),"GA4 sessions may dip; GSC unaffected",client,2026-02-20,,
```

Rules:
- Log client and developer changes too, not only SEO work. Most unexplained movements trace back to an unlogged release.
- One row per change; link to the PR/ticket if there is one.
- Mirror important rows as GA4 annotations so charts carry the context.
- Review date: 2 weeks for indexing changes, 4–6 weeks for title/content changes, 28+ days after release for CWV.
