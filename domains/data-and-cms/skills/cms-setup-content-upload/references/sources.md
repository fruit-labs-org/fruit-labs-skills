# Sources (checked 2026-12-18)

WordPress
- WP-CLI `wp post create`: https://developer.wordpress.org/cli/commands/post/create/
- WP-CLI `wp media import`: https://developer.wordpress.org/cli/commands/media/import/
- WP-CLI `wp import`: https://developer.wordpress.org/cli/commands/import/
- WP-CLI `wp search-replace`: https://developer.wordpress.org/cli/commands/search-replace/
- REST API authentication (Application Passwords, WP 5.6+, HTTPS): https://developer.wordpress.org/rest-api/using-the-rest-api/authentication/
- REST API pagination (`per_page` cap 100, `X-WP-Total`, `X-WP-TotalPages`): https://developer.wordpress.org/rest-api/using-the-rest-api/pagination/

Shopify
- Product CSV import/export (columns, overwrite rules, UTF-8 + LF, 3 options, 250 images): https://help.shopify.com/en/manual/products/import-export/using-csv
- `productSet` mutation (sync semantics, `synchronous`, 2048 variants default): https://shopify.dev/docs/api/admin-graphql/latest/mutations/productSet
- Bulk operation imports (JSONL ≤ 100 MB, 24 h, concurrency by API version): https://shopify.dev/docs/api/usage/bulk-operations/imports
- API limits (variant creation throttle, backoff): https://shopify.dev/docs/api/usage/limits
- REST Admin API legacy status: https://shopify.dev/docs/api/admin-rest

Webflow
- Import content into the CMS (4 MB, field rules, Item ID matching): https://help.webflow.com/hc/en-us/articles/33961290794771
- Dynamic content (collection list) limits: https://help.webflow.com/hc/en-us/articles/33961370432275
- 2026 plan changes (Premium: 20,000 items, 40 collections): https://webflow.com/blog/simplified-plans-and-updated-pricing-2026
- Data API rate limits: https://developers.webflow.com/data/reference/rate-limits
- Create items (bulk, 100 per request, `isDraft`): https://developers.webflow.com/data/reference/cms/collection-items/staged-items/create-items

Accessibility
- WCAG 2.2, SC 1.1.1 Non-text Content: https://www.w3.org/TR/WCAG22/#non-text-content

Unverified: Shopify CSV file-size cap (not on the official page; commonly quoted 15 MB). Item caps for Webflow plans other than Premium (pricing page not retrievable at check time).
