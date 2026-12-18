# Fix prioritisation

## Score each finding
| Factor | 3 | 2 | 1 |
|---|---|---|---|
| **Reach** | Sitewide or money templates | One section / dozens of URLs | A few URLs |
| **Severity** | Blocks crawl/index or causes deindexing | Weakens ranking/CTR signals clearly | Hygiene / best practice |
| **Confidence** | Documented by Google + seen in our data | Documented or seen, not both | Industry opinion |
| **Effort (inverse)** | Config / one template | Several templates or content batch | Re-platform / large rewrite |

Score = Reach × Severity × Confidence + Effort bonus (3/2/1). Sort descending, then sanity-check by hand.

## Priority bands
- **P1 (this sprint)**: anything that removes or blocks indexing of pages that matter (stray `noindex`, robots.txt blocks, broken canonicals, 5xx, redirect loops, hacked content, manual action), plus migrations losing redirects.
- **P2 (next 4–8 weeks)**: template-level CWV failures, duplicate clusters, internal linking to key pages, hreflang errors, missing/invalid structured data on supported types, title/H1 templates that ignore intent.
- **P3 (backlog)**: alt text gaps on decorative-heavy pages, minor heading order, meta description polish, sitemap `lastmod` hygiene.

## Owner types
- **Content**: editor can fix in the CMS.
- **Template**: developer change to a layout/component.
- **Server/infra**: redirects, headers, caching, CDN, robots.txt.

## Success metric per fix (examples)
| Fix | How we'll know |
|---|---|
| Removed stray noindex | URL Inspection "Indexed"; Page indexing count drops for that reason; impressions return |
| Canonical alignment | Google-selected canonical = declared on sample URLs |
| CWV template fix | CWV report group moves to Good after the 28-day window |
| Title rewrite on a template | CTR change on those pages, same average position band, 4+ weeks, vs control pages |
| Internal links to key pages | Crawl depth reduced; impressions/positions for target queries |

Never promise rankings. Promise the change, the measurement and the review date.
