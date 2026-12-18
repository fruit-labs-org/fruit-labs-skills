# Core Web Vitals and structured data

## Core Web Vitals thresholds (web.dev, verified 2026-12-18)
Assessed at the 75th percentile of page loads, mobile and desktop separately.

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP (loading) | ≤ 2.5 s | 2.5–4 s | > 4 s |
| INP (responsiveness) | ≤ 200 ms | 200–500 ms | > 500 ms |
| CLS (visual stability) | ≤ 0.1 | 0.1–0.25 | > 0.25 |

INP replaced FID in March 2024. Lab tools cannot measure INP fully; use Total Blocking Time as a lab proxy.

### Field vs lab
- Field = CrUX (Search Console CWV report, PageSpeed Insights top section, CrUX dashboard/API). Needs enough traffic; low-traffic URLs fall back to origin-level data.
- Lab = Lighthouse / DevTools. Reproducible, good for finding causes, not for pass/fail.
- Search Console groups similar URLs; fix the template, then "Validate fix" (28-day field window, so results lag).

### LCP: usual causes → fixes
| Cause | Fix |
|---|---|
| Hero image discovered late (CSS background, JS-inserted, lazy-loaded) | Plain `<img>` in HTML, no `loading="lazy"` on the LCP image, `fetchpriority="high"` |
| Slow TTFB (uncached HTML, slow origin) | Page/edge caching, CDN, fewer redirects |
| Large image | Right-size with `srcset`/`sizes`, AVIF/WebP, compress |
| Render-blocking CSS/JS, web fonts | Inline critical CSS, `defer` scripts, `font-display: swap` or optional, preload the one key font |
| Client-side rendered content | SSR/SSG for the main content |

### INP: usual causes → fixes
| Cause | Fix |
|---|---|
| Long tasks from third-party scripts (tag managers, chat widgets, A/B tools) | Audit tags, delay non-essential ones, remove unused |
| Heavy event handlers | Do the visual update first, yield (`scheduler.yield()` where supported, or `setTimeout`), move work off the main thread |
| Huge DOM / expensive re-renders | Reduce DOM size, virtualise long lists, avoid layout thrashing |
| Hydration of big JS bundles | Code-split, partial/islands hydration |

### CLS: usual causes → fixes
| Cause | Fix |
|---|---|
| Images/iframes/ads without dimensions | `width`/`height` attributes or `aspect-ratio`; reserve ad slots |
| Late-injected banners (cookie, promo) | Overlay instead of pushing content, or reserve space |
| Web font swap changing metrics | `size-adjust`/fallback font metrics, preload |
| Animations of layout properties | Animate `transform`/`opacity` only |

## Structured data: what Google supports (search gallery, checked 2026-12-18)
Article, Breadcrumb, Carousel (with Recipe, Course list, Restaurant or Movie), Course list, Dataset, Discussion forum, Education Q&A, Employer aggregate rating, Event, Image metadata, Job posting, Local business, Math solver, Movie, Organization, Product (incl. merchant listings), Profile page, Q&A, Recipe, Review snippet, Software app, Speakable (news, limited), Subscription and paywalled content, Vacation rental, Video.

Re-check the gallery on the audit date: Google retires features often.

### Retired or no longer shown (from the Search Central updates log)
- **FAQ** rich results: deprecated, no longer shown from 7 May 2026; docs removed June 2026.
- **HowTo** rich results: removed in 2023 (Search Central blog, Aug 2023).
- **Practice problem**: removed January 2026.
- **Course info, Estimated salary, Learning video, Special announcement, Vehicle listing**: docs removed September 2025.
- **Sitelinks search box**: removed November 2024.
- **ClaimReview**: flagged for change in June 2025 and absent from the current gallery; check status before recommending.

FAQPage/HowTo markup is harmless and may still help other consumers that read schema.org, but never promise a Google rich result from it.

### Rules that cause most errors
- JSON-LD in the HTML (Google also reads Microdata/RDFa; JSON-LD is easiest to maintain).
- Markup must match visible content. Hidden or invented ratings, prices or authors violate the structured data policies and can earn a manual action.
- Self-serving reviews: review snippets for LocalBusiness/Organization about yourself aren't eligible.
- Required vs recommended properties differ per type; the Rich Results Test shows which are missing.
- Valid schema.org ≠ eligible for a rich result. Eligibility ≠ guaranteed display.

### Minimal templates (replace placeholders)
```json
{"@context":"https://schema.org","@type":"Organization","name":"<brand>","url":"https://www.example.com/","logo":"https://www.example.com/logo.png","sameAs":["https://social.example.com/<brand>"]}
```
```json
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"<Section>","item":"https://www.example.com/section/"},
 {"@type":"ListItem","position":2,"name":"<Page>","item":"https://www.example.com/section/page/"}]}
```
```json
{"@context":"https://schema.org","@type":"Article","headline":"<title>","datePublished":"2026-01-15","dateModified":"2026-03-02","author":[{"@type":"Person","name":"<author>","url":"https://www.example.com/authors/<slug>/"}],"image":["https://www.example.com/img/hero-16x9.jpg"]}
```
