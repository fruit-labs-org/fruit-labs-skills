# Performance: Core Web Vitals method

## Thresholds (web.dev; unchanged as of Dec 2026)
| Metric | Good | Poor | Measured at |
|---|---|---|---|
| LCP | ≤ 2.5 s | > 4.0 s | p75 of page loads |
| INP | ≤ 200 ms | > 500 ms | p75 of page loads |
| CLS | ≤ 0.1 | > 0.25 | p75 of page loads |
A page/origin passes only when all three are good. Field data (CrUX) is a 28-day rolling window.

## Tools
- Field: PageSpeed Insights (CrUX), Search Console CWV report, RUM with the `web-vitals` library (`onLCP`, `onINP`, `onCLS` with attribution build).
- Lab: Lighthouse CLI, Chrome DevTools Performance panel (Live metrics + CPU 4× / network throttling), WebPageTest for filmstrips.
- Bundles: `@next/bundle-analyzer`, `source-map-explorer`.

## LCP breakdown (fix the biggest part)
1. TTFB → cache HTML (static/ISR/`use cache`), CDN, fewer redirects, faster DB.
2. Resource load delay → LCP image discoverable in HTML; `priority`/`fetchPriority="high"`; no lazy-load; no client-side render of hero.
3. Resource load time → AVIF/WebP, `sizes` correct, served from same origin/CDN.
4. Render delay → fewer render-blocking CSS/JS; fonts via `next/font`; avoid hydration-gated hero.

## INP
- Interaction = input delay + processing + presentation delay.
- Causes: long tasks from third-party scripts, big React re-renders, layout thrash, huge DOM (> 1,500 nodes is a smell).
- Fixes: `startTransition` for non-urgent updates; `useDeferredValue` for filtered lists; memoize expensive children; virtualize long lists (TanStack Virtual); split heavy handlers and yield; CSS `content-visibility: auto` for off-screen sections; remove/defer third parties.
- React Compiler (stable since 2025) auto-memoizes; enable it in Next.js config when the codebase follows the Rules of React.

## CLS
- Width/height or `aspect-ratio` on every image, video, iframe, ad slot.
- Reserve space for banners, cookie bars (overlay rather than push), spinners.
- `next/font` size-adjusted fallbacks; avoid FOIT/late swaps.
- Animate `transform`/`opacity`, not `top`/`height`.
- bfcache eligibility (no `unload` handlers) helps back/forward navigations.

## Budgets (starting points, adjust per project)
- Marketing page: ≤ 200 KB compressed JS, ≤ 100 KB CSS, LCP image ≤ 150 KB.
- App route: first-load JS shown by `next build` tracked in CI; fail on +10 % regression.

## Lighthouse commands
```bash
npx lighthouse https://example.com --preset=perf --form-factor=mobile \
  --screenEmulation.mobile --throttling-method=simulate \
  --output=json --output=html --output-path=./reports/lh-home
npx @axe-core/cli https://example.com --save reports/axe-home.json
```
Run 3 times and take the median; lab scores vary ±5.
