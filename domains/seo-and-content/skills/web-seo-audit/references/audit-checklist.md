# SEO audit checklist

Mark each item Pass / Fail / N/A with evidence. "Fail" items go to the fix list.

## 1. Context and access
- [ ] Search Console property verified (prefer a Domain property: covers http/https and all subdomains).
- [ ] Owner/Full access available, or exports received: Performance (16 months), Page indexing, Sitemaps, CWV, Enhancements, Manual actions, Security issues.
- [ ] GA4 organic landing page report (Session default channel group = Organic Search) for the same range.
- [ ] Known changes listed with dates: releases, migrations, template changes, content pruning.
- [ ] Search Status Dashboard checked for ranking/crawling/indexing incidents around any drop date.

## 2. Crawlability
- [ ] `robots.txt` returns 200 (a 5xx can make Google pause crawling; a 404 means "no restrictions").
- [ ] No `Disallow` on CSS/JS needed for rendering, or on pages that must be indexed.
- [ ] `Sitemap:` line present with absolute URL(s).
- [ ] Important pages reachable by plain `<a href>` links (not only JS click handlers or forms).
- [ ] No infinite spaces (calendars, faceted filters, session IDs) left open to crawl without a plan.
- [ ] Server errors (5xx) and redirect errors near zero in Page indexing / Crawl stats.

## 3. Indexing
- [ ] Each Page indexing reason classified as intended or bug, with example URLs.
- [ ] Money pages are "Indexed" in URL Inspection; Google-selected canonical = declared canonical.
- [ ] `noindex` only where intended (staging leftovers are the classic disaster: check meta and `X-Robots-Tag` header).
- [ ] Soft 404s: empty category/search pages return 404/410 or carry real content.
- [ ] Thin or near-duplicate pages (tag pages, location pages with swapped city names) consolidated, improved or noindexed.
- [ ] Staging/dev hosts blocked by authentication, not just robots.txt.

## 4. Sitemaps
- [ ] Only canonical, indexable, 200 URLs; no redirects, no noindex.
- [ ] Limit per file respected (50,000 URLs or 50 MB uncompressed; use a sitemap index beyond).
- [ ] `lastmod` reflects real content changes, not build time.
- [ ] Submitted vs indexed gap explained per sitemap (split sitemaps by template to see where the gap is).

## 5. Canonicals, redirects, duplicates
- [ ] Exactly one `rel=canonical`, absolute, in `<head>`, on every indexable page.
- [ ] http → https, non-www ↔ www, trailing slash and case normalised with single-hop 301s.
- [ ] No redirect chains > 1 hop on internal links; no internal links to 3xx/4xx.
- [ ] Parameter URLs canonicalise to the clean URL; pagination pages self-canonicalise (don't canonicalise page 2 to page 1).
- [ ] Old URLs from previous migrations still 301 to the closest equivalent.

## 6. International (if multi-locale)
- [ ] hreflang via one method (HTML, HTTP header or sitemap), not conflicting mixes.
- [ ] Valid codes: ISO 639-1 language, optional ISO 3166-1 alpha-2 region; no `en-UK`, `en-EU`.
- [ ] Self-reference and return links on every alternate; fully qualified URLs.
- [ ] hreflang targets are canonical, indexable, 200 pages.
- [ ] `x-default` for the language selector or redirecting home page.
- [ ] No forced IP/Accept-Language redirect that stops Googlebot (crawls mostly from the US) reaching other locales; offer a banner instead.
- [ ] Titles, descriptions and on-page copy actually localized (not just the URL).

## 7. Performance and page experience
- [ ] Field CWV (p75, mobile and desktop): LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- [ ] Failing URL groups mapped to templates; lab diagnosis attached.
- [ ] HTTPS everywhere; no mixed content.
- [ ] Mobile: viewport meta, readable without zoom, tap targets usable.
- [ ] No intrusive interstitials covering main content on arrival from search.

## 8. Structured data
- [ ] JSON-LD parses (`scripts/onpage_check.py`) and passes the Rich Results Test.
- [ ] Types used are in Google's current search gallery for the intended feature; others kept only for non-Google consumers, labelled as such.
- [ ] Markup describes visible content; no review markup for self-serving reviews of your own business on LocalBusiness/Organization.
- [ ] Organization (logo, url, sameAs) on the home page; BreadcrumbList on deep templates; Product/Article etc. per template.
- [ ] Enhancement reports in Search Console have no errors on key templates.

## 9. On-page (per template)
- [ ] Unique `<title>` that leads with the primary topic and the page's distinct value; brand at the end.
- [ ] Meta description written for the click (Google may rewrite it); unique per page.
- [ ] One visible H1 matching the page's promise; logical H2/H3 order.
- [ ] Main content in HTML (or reliably rendered); key text not inside images.
- [ ] Images: descriptive file names, alt text where informative, width/height set (CLS), modern formats, lazy-load below the fold only.
- [ ] `html lang` correct.
- [ ] Author/organisation information visible where trust matters (YMYL topics).

## 10. Internal linking and architecture
- [ ] Key pages ≤ 3 clicks from home.
- [ ] No orphans (in sitemap or analytics but not linked).
- [ ] Descriptive anchors; no sitewide "click here".
- [ ] Breadcrumbs reflect hierarchy.
- [ ] Navigation not bloated with hundreds of links that dilute priority.

## 11. Content and policy
- [ ] No pages that look like scaled content abuse (many near-identical, low-value pages, generated or not).
- [ ] No third-party content hosted mainly to exploit the site's ranking (site reputation policy).
- [ ] Hacked content / spam UGC check: `site:` search for odd paths, Security issues report.
- [ ] Manual actions: none.
