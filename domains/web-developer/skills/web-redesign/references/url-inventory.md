# URL inventory and content decisions

## Sources to merge (dedupe on normalised path)
1. Crawl: Screaming Frog SEO Spider (free up to 500 URLs), or `npx linkinator https://example.com --recurse --format csv > crawl.csv`.
2. XML sitemap(s): `/sitemap.xml`, `/sitemap_index.xml`, `robots.txt` Sitemap lines.
3. Search Console → Performance → Pages (12 months) and Pages (indexing) export.
4. Analytics landing pages (12 months).
5. Backlinks: Search Console → Links → Top linked pages (plus a third-party tool if available).
6. CMS export (catches drafts, PDFs, media URLs).
7. Server logs (expert): URLs bots and users actually hit.

## Columns
`url, status, template, title, meta_description, h1, canonical, indexable, clicks_12m, impressions_12m, sessions_12m, conversions_12m, backlinks, word_count, decision, new_url, notes`

## Decision rules
| Situation | Decision |
|---|---|
| Has clicks, conversions or backlinks | Keep (same URL if possible) or 301 to the new equivalent |
| Thin, overlapping pages on one topic | Merge into the strongest; 301 others to it |
| No traffic, no links, outdated | Remove: 410, or 301 to a genuinely relevant parent |
| PDFs and media with links | Keep URL or 301 the file |
| Parameter/duplicate URLs | Canonicalise; no redirect needed unless indexed |

## URL style for the new site
- Lowercase, hyphens, no file extensions, no dates unless news, one trailing-slash policy (redirect the other).
- Don't change a good URL just for style. Every changed URL is a risk.

## Normalisation rules to implement alongside the map
- `http` → `https`, `www` ↔ apex (pick one), trailing slash policy, lowercase, strip `index.html`/`.php`. Make these single-hop combined with the map (no chain of http→https→www→new).

## Where redirects live
- Next.js: `redirects()` in `next.config.ts` (fine for hundreds; for thousands, a lookup in `proxy.ts` or at the CDN/edge).
- Cloudflare: Bulk Redirects / `_redirects` file on Pages.
- Nginx/Caddy/Traefik: map file.
- WordPress: server level preferred over plugins for speed.
