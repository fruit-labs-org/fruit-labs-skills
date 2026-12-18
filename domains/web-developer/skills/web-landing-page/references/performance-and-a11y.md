# Performance and accessibility for marketing pages

## Core Web Vitals (web.dev, assessed at the 75th percentile of page loads, same thresholds for mobile and desktop)

| Metric | Good | Poor |
|---|---|---|
| LCP | ≤ 2,500 ms | > 4,000 ms |
| INP | ≤ 200 ms | > 500 ms |
| CLS | ≤ 0.1 | > 0.25 |

Field data (CrUX / PageSpeed Insights) is what Google uses. A new site has none: use Lighthouse mobile as a lab proxy and say so.

## LCP recipe

1. Identify the LCP element (Lighthouse "Largest Contentful Paint element"). Usually the hero image or H1.
2. Image: AVIF or WebP, sized to its rendered width ×2 max, `srcset` + `sizes`, explicit `width`/`height`, `fetchpriority="high"`, no `loading="lazy"`.
   - Astro: `<Image src={hero} alt="…" loading="eager" fetchpriority="high" />` from `astro:assets`.
   - Next.js 16: `<Image … priority />` (or `preload`, check current docs for the prop name in your version). Note Next 16 defaults `images.qualities` to `[75]` and removed size 16 from `imageSizes`.
3. No render-blocking third-party CSS/JS in `<head>`. Inline critical CSS only if the stylesheet is large.
4. Host on a CDN; TTFB under ~800 ms helps LCP.

## CLS recipe

- Dimensions on images, iframes, video, ad slots.
- Fonts: self-host WOFF2, `font-display: swap`, use a fallback with matching metrics (`size-adjust`, `ascent-override`) or the framework's font tool (`next/font`, Astro 6 Fonts API).
- Never insert banners above existing content after load; reserve space for cookie banners (fixed/overlay at the bottom is fine).

## INP recipe

- Marketing pages rarely fail INP unless heavy third-party scripts (chat widgets, tag managers) run on the main thread. Load chat widgets on interaction ("Chat with us" button injects the script).
- Break long tasks (> 50 ms); avoid huge hydration on Astro: use islands (`client:visible`) only where needed.

## WCAG 2.2 AA checks that catch most landing-page failures

- 1.1.1 Non-text content: meaningful `alt`; decorative images `alt=""`.
- 1.3.1 Info and relationships: one H1, headings in order, lists as lists, form labels.
- 1.4.3 Contrast: 4.5:1 body, 3:1 large text (≥ 24 px, or ≥ 18.66 px bold). 1.4.11: 3:1 for UI component boundaries and focus indicators.
- 1.4.10 Reflow: usable at 320 CSS px wide without 2-D scrolling.
- 2.1.1 Keyboard: everything works by keyboard; carousels and modals included.
- 2.4.7 Focus visible / 2.4.11 Focus not obscured (minimum, new in 2.2): sticky headers must not cover the focused element (use `scroll-padding-top`).
- 2.5.8 Target size (minimum, new in 2.2): ≥ 24×24 CSS px or enough spacing.
- 3.3.1/3.3.3 Error identification and suggestion on the form, announced (`aria-live="polite"`, `aria-describedby` on the field).
- 3.3.8 Accessible authentication (new in 2.2): don't make a CAPTCHA puzzle the only path; Turnstile's managed/invisible mode avoids puzzles for most users.
- 2.3.3 / `prefers-reduced-motion`: disable parallax and auto-animations when set.

## Tools (no install needed beyond npx)

- `npx lighthouse https://<url> --form-factor=mobile --output=html --output-path=./lighthouse.html`
- `npx @axe-core/cli https://<url>` for automated a11y (catches ~30–40 % of issues; still do the keyboard pass).
- PageSpeed Insights (pagespeed.web.dev) for field data once the site has traffic.
