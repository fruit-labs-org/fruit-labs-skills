# Core Web Vitals: measure, diagnose, fix

## Thresholds (75th percentile of page loads, same on mobile and desktop)
| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP (loading) | ≤ 2.5 s | 2.5–4.0 s | > 4.0 s |
| INP (responsiveness) | ≤ 200 ms | 200–500 ms | > 500 ms |
| CLS (visual stability) | ≤ 0.1 | 0.1–0.25 | > 0.25 |

## Measurement rules
- **Field data (CrUX, real Chrome users) is what counts.** Lab data (Lighthouse) is for debugging.
  - CrUX is a rolling 28-day window, so a fix shows fully in field data about 4 weeks later.
- **Low-traffic pages** may have no URL-level CrUX data. Use the origin-level data, and add your own RUM (the `web-vitals` JS library, sending to your analytics).
- **Lighthouse varies run to run.** Run it 3–5× and report the median. Use the same device preset, throttling and location before and after.
- **Lighthouse can't measure INP** because nobody interacts with the page. Use Total Blocking Time as the lab proxy, and reproduce INP in Chrome DevTools Performance with a 4× CPU slowdown on real interactions.
- **WebPageTest filmstrips** show *when* things paint. They're good for client reports.

## LCP: find the element first
DevTools → Performance → the LCP marker, or the Lighthouse "Largest Contentful Paint element" item. Then split LCP into its 4 parts:
1. **TTFB:** aim for under about 0.8 s.
   - Fix with a full-page cache (CDN or server), slow-query fixes, closer hosting, and fewer redirect hops.
2. **Resource load delay** (time until the browser starts fetching the LCP resource):
   - Make the image discoverable in the HTML: no JS-inserted hero, no CSS background for the LCP.
   - `<link rel="preload" as="image" fetchpriority="high">` when it's late.
   - **Never `loading="lazy"` on the LCP image.**
3. **Resource load time:**
   - Use the right dimensions (`srcset`/`sizes`) in AVIF or WebP, served from a CDN.
   - Keep the hero image small enough for 4G. Check the actual bytes in DevTools.
4. **Element render delay:**
   - Render-blocking CSS and JS: inline the critical CSS, `defer` the scripts.
   - Web fonts hiding text: `font-display: swap` or `optional`.
   - A/B or anti-flicker snippets that hide the page: remove them.

## INP: long tasks on the main thread
- **Diagnose:** a DevTools Performance recording of the real interaction (typing, menu, add-to-cart), or the web-vitals attribution build (`onINP` with attribution) in the field.
- **Input delay:** the main thread is busy when the user clicks. Cut and defer third-party tags (chat widgets, tag managers, heatmaps) and split long tasks (> 50 ms).
- **Processing time:** heavy event handlers.
  - Do only the visual update first, then yield (`await scheduler.yield()` where supported, with a `setTimeout` fallback), then do the rest.
  - Avoid forced synchronous layout (reading layout right after a write).
- **Presentation delay:** huge DOMs, expensive style recalcs, big re-renders. Use `content-visibility: auto` for off-screen sections, and virtualise long lists.
- **Frameworks:** reduce hydration cost (islands, partial hydration, server components) and memoise expensive renders.

## CLS
- Give every `img`/`video`/`iframe` `width`/`height` attributes or a CSS `aspect-ratio`.
- Reserve slots for ads, embeds and cookie banners. Overlay banners instead of pushing content down.
- Fonts: use metric-matched fallbacks (`size-adjust`, `ascent-override`) or `font-display: optional`.
- Animate with `transform` and `opacity` only, never `top`/`left`/`height`.
- Back/forward cache eligibility helps all the metrics. Avoid `unload` handlers and `Cache-Control: no-store` on HTML unless it's needed.

## WordPress specifics (the most common case)
- Use one page-cache layer (host-level or one plugin) plus a CDN. Remove duplicate optimiser plugins.
- Audit plugins: deactivate on staging one at a time and measure. Page builders and slider plugins are the usual cost.
- Serve images through the host or plugin as AVIF/WebP, regenerate the thumbnails, and exclude the hero from lazy-load.
- Use a current PHP version supported by the host and an object cache (Redis) for dynamic pages such as carts.
- Database: clean expired transients and autoloaded options bloat. Back up first.

## Budgets (starting points, adjust per project)
- JS shipped to mobile: keep it small. Every 100 KB of JS costs parse and execute time on low-end phones. Track it per template.
- Third-party scripts: each needs an owner and a reason. Load them after the main interaction is ready.
- Keep the DOM size moderate. Lighthouse flags large DOMs.
