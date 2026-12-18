# SEO and content cheatsheet

## Indexing
- robots.txt blocks crawling, not indexing. To remove a page: `noindex` and keep it crawlable.
- Classify every Search Console "Not indexed" reason as intended or a bug before reporting.
- One absolute `rel=canonical` per page; sitemap, redirects and internal links must agree.
- Sitemap: only canonical, indexable, 200 URLs; accurate `lastmod`.

## Core Web Vitals (p75, field data)
- LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- Judge on CrUX/Search Console field data; use Lighthouse only to diagnose.

## Structured data
- Only types in Google's current search gallery; must match visible content.
- Don't sell FAQ/HowTo markup as a rich-result win; check the updates log.
- Validate with the Rich Results Test.

## International
- hreflang: valid ISO codes (`en-GB`, not `en-UK`), self-reference, return links, `x-default`.
- Localise titles and meta, not only body copy; keep a glossary and translation memory.

## Audit habits
- Audit by template, not just the home page.
- Plot a traffic drop against the Search Status Dashboard and release log first.
- 10–20 prioritised fixes with owner, effort and success metric; rest in appendix.
- Titles: lead with the main term; ~50–60 characters is a heuristic only.

## Content
- Plain language, one promise per page, answer the query in the first screen.
- Fact-check every claim; cite sources; date and author visible.
- Brief before drafting: audience, intent, keyword, proof, call to action.

## Email
- SPF, DKIM, DMARC aligned; one-click unsubscribe; consent recorded.
- Send from a warmed, authenticated domain.

## AI search
- llms.txt is an unratified proposal; no guarantee of use or citation.
- Separate training, search and user-fetch crawler tokens in robots.txt.
- Content must be in raw HTML; measure with a monthly question test.

## Retainer
- Baseline first, change log always, monthly report: done, results, next.
