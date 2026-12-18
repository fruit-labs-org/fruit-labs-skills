# Sources (checked 2026-12-18)

## Core Web Vitals
- Web Vitals overview (good thresholds, 75th percentile, mobile/desktop split): https://web.dev/articles/vitals
- LCP thresholds (2.5 s / 4.0 s) and candidate elements: https://web.dev/articles/lcp
- INP thresholds (200 ms / 500 ms), successor to FID: https://web.dev/articles/inp
- CLS thresholds (0.1 / 0.25), session windows, 500 ms input exclusion: https://web.dev/articles/cls
- Optimize LCP: https://web.dev/articles/optimize-lcp
- Fetch Priority API (`fetchpriority="high"`): https://web.dev/articles/fetch-priority
- Font best practices (preload, `font-display`, fallback metrics): https://web.dev/articles/font-best-practices
- TTFB guidance: https://web.dev/articles/ttfb
- `web-vitals` library: https://github.com/GoogleChrome/web-vitals
- PageSpeed Insights (lab + CrUX field data): https://pagespeed.web.dev/

## Accessibility
- WCAG 2.2 (2.4.11, 2.5.8, 3.3.7, 3.3.8, contrast): https://www.w3.org/TR/WCAG22/

## Analytics and experiments
- GA4 recommended events (`generate_lead`, `sign_up`): https://developers.google.com/analytics/devguides/collection/ga4/reference/events
- Sample size calculator and A/B pitfalls (peeking): https://www.evanmiller.org/ab-testing/sample-size.html · https://www.evanmiller.org/how-not-to-run-an-ab-test.html
- Lehr's rule of thumb (n ≈ 16σ²/δ²) is standard power-analysis practice for 80% power, α = 0.05; treat results as estimates and use a calculator for final numbers.

## UX of landing pages and forms
- NN/g on carousels (low engagement beyond the first slide): https://www.nngroup.com/articles/designing-effective-carousels/
- NN/g five-second test / first impressions: https://www.nngroup.com/articles/first-impressions-human-automaticity/
- Form design (labels above fields, placeholder pitfalls): https://www.nngroup.com/articles/form-design-placeholders/
- HTML `autocomplete` tokens (MDN): https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete

## Consumer protection (fake reviews, urgency)
- US FTC rule on fake reviews and testimonials (2024): https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials (site blocks scripted checks; found via search) · Federal Register text: https://www.govinfo.gov/content/pkg/FR-2024-08-22/html/2024-18519.htm
- Get local legal review for consent banners, marketing opt-ins and claims.

## Proven practice (anonymised)
- Real fonts and real copy in early client previews; localhost preview + screenshots + approval before deploying. The conversion, CWV and experiment method in this skill is researched (starter), not yet proven on a paid job.
