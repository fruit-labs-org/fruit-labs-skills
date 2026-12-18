# Sources (checked 2026-12-18)

- Core Web Vitals overview and "good" thresholds at p75: https://web.dev/articles/vitals
- Threshold bands (good / needs improvement / poor): https://web.dev/articles/defining-core-web-vitals-thresholds
- Page indexing report reasons and "Validate fix": https://support.google.com/webmasters/answer/7440203
- robots.txt is not a way to keep pages out of Google; use noindex: https://developers.google.com/search/docs/crawling-indexing/robots/intro
- Block indexing with noindex: https://developers.google.com/search/docs/crawling-indexing/block-indexing
- Canonicalization: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- Sitemaps (limits, lastmod): https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- Localized versions / hreflang rules, invalid codes like `UK`: https://developers.google.com/search/docs/specialty/international/localized-versions
- Structured data search gallery (supported types): https://developers.google.com/search/docs/appearance/structured-data/search-gallery
- Structured data general guidelines: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Search Central documentation updates log (FAQ deprecation May 2026, removals 2025–2026): https://developers.google.com/search/updates
- FAQ rich result deprecation notice: https://developers.google.com/search/docs/appearance/structured-data/faqpage
- HowTo/FAQ changes 2023 (HowTo removal): https://developers.google.com/search/blog/2023/08/howto-faq-changes
- Title links: https://developers.google.com/search/docs/appearance/title-link
- Snippets / meta descriptions: https://developers.google.com/search/docs/appearance/snippet
- Spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Google Search Status Dashboard: https://status.search.google.com/
- URL Inspection tool: https://support.google.com/webmasters/answer/9012289
- Rich Results Test: https://search.google.com/test/rich-results
- PageSpeed Insights: https://pagespeed.web.dev/
- WCAG 2.2 (3.1.1 Language of Page, 1.1.1 Non-text Content): https://www.w3.org/TR/WCAG22/

Notes:
- Title/description character ranges in `scripts/onpage_check.py` are practitioner heuristics, not Google limits (Google truncates by width and may rewrite).
- The HowTo 2023 blog URL is cited from memory of the announcement; the search gallery (checked) confirms HowTo is not a supported type.
