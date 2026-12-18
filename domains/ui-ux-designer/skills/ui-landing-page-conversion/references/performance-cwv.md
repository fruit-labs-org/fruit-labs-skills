# Core Web Vitals for landing pages

Measured at the **75th percentile** of page loads, segmented mobile vs desktop.

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP (Largest Contentful Paint) | ≤ 2.5 s | 2.5–4.0 s | > 4.0 s |
| INP (Interaction to Next Paint) | ≤ 200 ms | 200–500 ms | > 500 ms |
| CLS (Cumulative Layout Shift) | ≤ 0.1 | 0.1–0.25 | > 0.25 |

INP replaced FID as the responsiveness vital (March 2024). CLS = largest burst ("session window": shifts < 1 s apart, max 5 s). Shifts within 500 ms of a tap/click/keypress are excluded; scroll is not an input for this rule.

Lab (Lighthouse) ≠ field (CrUX, real users). Lighthouse can't measure INP (it reports Total Blocking Time as a proxy). Ship lab-good, then confirm field p75 after ~28 days of traffic.

## LCP fixes (the hero is usually the LCP element)
```html
<img src="/hero-1200.avif" srcset="/hero-800.avif 800w, /hero-1200.avif 1200w, /hero-1600.avif 1600w"
     sizes="(max-width: 768px) 100vw, 50vw" width="1200" height="800"
     alt="Technician replacing a phone screen" fetchpriority="high" decoding="async">
```
- Never `loading="lazy"` on the LCP image. Lazy-load below-the-fold images only.
- Prefer `<img>` over CSS `background-image` for the hero (discoverable early).
- AVIF/WebP, sized for the slot; aim < ~200 KB for the mobile hero.
- Text hero? Then the font is the LCP risk: see fonts below.
- Server: CDN, caching, compression; TTFB under ~0.8 s.
- No client-side rendering for the hero; send it in the HTML.

## Fonts (show the real font early, without hurting LCP/CLS)
```html
<link rel="preload" href="/fonts/Brand-Variable.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face { font-family: "Brand"; src: url(/fonts/Brand-Variable.woff2) format("woff2");
             font-weight: 100 900; font-display: swap; }
@font-face { font-family: "Brand Fallback"; src: local("Arial");
             size-adjust: 104%; ascent-override: 92%; descent-override: 24%; } /* tune to the brand font */
body { font-family: "Brand", "Brand Fallback", system-ui, sans-serif; }
</style>
```
- Preload only the 1–2 files used above the fold; subset to needed scripts (e.g. Latin).
- Self-host when licensing allows (one less connection).
- Metric-matched fallback (`size-adjust`, `ascent-override`) keeps the swap from shifting layout.

## CLS fixes
- `width`/`height` (or `aspect-ratio`) on all images, videos, iframes, ad slots.
- Reserve space for cookie banners, promo bars and embeds, or overlay them without moving content.
- Don't inject content above existing content after load.
- Animate with `transform`/`opacity`, not `top`/`height`.

## INP fixes
- Keep main-thread tasks < 50 ms; split long tasks; defer non-critical JS (`defer`, `type="module"`).
- Audit third-party tags (chat widgets, heatmaps, multiple analytics); load after consent and after interaction where possible.
- Form handlers: update UI first (button state), then do work.

## Check commands
- Chrome DevTools → Lighthouse (mobile) or Performance panel (shows LCP element, layout shifts, interactions).
- PageSpeed Insights for field data (CrUX) once the URL has traffic.
- `web-vitals` JS library to send LCP/INP/CLS from real users into your analytics.
