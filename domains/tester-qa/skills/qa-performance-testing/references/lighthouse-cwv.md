# Lighthouse, Lighthouse CI and Core Web Vitals

## Core Web Vitals thresholds (p75 of page views, mobile and desktop separately)
| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP (loading) | ≤ 2.5 s | 2.5–4.0 s | > 4.0 s |
| INP (responsiveness; replaced FID) | ≤ 200 ms | 200–500 ms | > 500 ms |
| CLS (visual stability) | ≤ 0.1 | 0.1–0.25 | > 0.25 |

## Field vs lab
- Field (real users): CrUX (Chrome UX Report, 28-day rolling, shown in PageSpeed Insights / Search Console), your own RUM (e.g. the `web-vitals` JS library). This is what CWV assessments use.
- Lab (Lighthouse, WebPageTest): one controlled load; great for debugging and catching regressions; no real interactions, so INP isn't measured; use Total Blocking Time (TBT) as a lab proxy.
- When they disagree, trust field for "is it good?", use lab to find "why?".

## Lighthouse CLI (Node 22+)
```
lighthouse https://staging.example.com/ \
  --only-categories=performance \
  --output=json --output=html --output-path=./lh/home \
  --chrome-flags="--headless" --quiet
```
- Defaults: mobile emulation, simulated slow 4G and 4× CPU slowdown. Desktop: `--preset=desktop`.
- `--throttling-method`: `simulate` (default behaviour), `devtools`, `provided` (no throttling; use when the network is already shaped).
- Lab scores vary; run 3–5 times and take the median; compare on the same machine/runner.

## Lighthouse CI (`@lhci/cli` 0.18.x)
`lighthouserc.json`:
```json
{
  "ci": {
    "collect": {
      "url": ["http://localhost:3000/", "http://localhost:3000/products/sample-item"],
      "startServerCommand": "npm run start",
      "numberOfRuns": 5
    },
    "assert": {
      "assertions": {
        "categories:performance": ["error", {"minScore": 0.9}],
        "categories:accessibility": ["error", {"minScore": 0.95}],
        "largest-contentful-paint": ["error", {"maxNumericValue": 2500, "aggregationMethod": "median"}],
        "cumulative-layout-shift": ["error", {"maxNumericValue": 0.1, "aggregationMethod": "median"}],
        "total-blocking-time": ["warn", {"maxNumericValue": 200, "aggregationMethod": "median"}],
        "resource-summary:script:size": ["warn", {"maxNumericValue": 350000}]
      }
    },
    "upload": { "target": "filesystem", "outputDir": "./lhci-reports" }
  }
}
```
- Run: `lhci autorun` (collect → assert → upload).
- `aggregationMethod`: `median`, `optimistic` (default), `pessimistic`, `median-run`. Use `median` for stable gates.
- `upload.target: temporary-public-storage` publishes reports to a public URL; don't use it for private/unreleased sites. Prefer `filesystem` or a self-hosted LHCI server.
- Resource-summary sizes in assertions are bytes (budgets.json uses kilobytes).
- Lighthouse performance score ≠ CWV pass. Report the metrics.

## Typical causes → fixes (hand to developers)
- LCP: slow TTFB (cache, CDN), render-blocking CSS/JS, LCP image lazy-loaded or not prioritised (`fetchpriority="high"`), huge hero image (serve AVIF/WebP at the right size).
- CLS: images/iframes/ads without dimensions, late-loading fonts without fallback metrics, banners injected above content.
- INP/TBT: long tasks from big JS bundles, heavy third-party scripts, expensive event handlers; split code, defer third parties, yield to the main thread.
