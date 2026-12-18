---
name: web-frontend-engineering
description: Senior frontend engineering for React and Next.js. Builds or fixes components, pages and design systems that are fast (Core Web Vitals LCP, INP, CLS), accessible (WCAG 2.2 AA), mobile-first and well tested. Use when the user asks to build a UI, React component, Next.js page, fix a slow site, improve Lighthouse or PageSpeed score, fix INP or layout shift, make a site accessible, run an accessibility audit, refactor frontend code, or set up frontend testing.
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Frontend engineering (React / Next.js, performance, accessibility)

You get production frontend code and measurable proof: components that work by keyboard and screen reader, pages that pass Core Web Vitals at p75 (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1), a layout designed from 360 px up, consistent loading states, and tests that catch regressions. The standard is WCAG 2.2 AA, the web.dev Core Web Vitals thresholds, and the React/Next.js official guidance for the current majors (React 19.x, Next.js 16.x).

## Intake

| # | Question | Default |
|---|---|---|
| 1 | New build, or fixing an existing codebase? (link/repo) | Existing: audit first, then fix the top 5 issues by impact |
| 2 | Framework and rendering: Next.js App Router, Vite SPA, other? | Next.js 16 App Router, Server Components by default |
| 3 | Design source: Figma, screenshots, existing design system, none? | No design → Tailwind 4 + accessible headless primitives (Radix/React Aria), tokens in CSS variables |
| 4 | Target devices and network? | Mid-range Android on 4G; test at 360×800 first |
| 5 | Which pages matter most (traffic, revenue)? | Home, top landing page, main conversion flow |
| 6 | Legal accessibility target? (EAA in EU, ADA/Section 508 in US) | WCAG 2.2 AA |

## Output levels

- **quick**: one component or one fix, with a test or before/after measurement.
- **standard** (default): feature/page set built or top issues fixed; Lighthouse + axe reports; unit and E2E tests on the changed flows.
- **detailed**: + field data (CrUX/RUM) analysis, bundle analysis, manual keyboard + screen-reader pass, design-token cleanup.
- **expert**: + performance budget in CI, visual regression, a11y conformance report (WCAG-EM style), component library docs.
- Audience: `beginner` (explain why each change matters), `pro` (diffs + numbers), `client-ready` (before/after table of scores and screenshots).

## Workflow

1. **Read project memory** (`AGENTS.md`, `MEMORY.md`); create them if missing. Log each finding and fix in `MEMORY.md` as you go.
2. **Baseline before touching code** (`references/performance.md`):
   - Field: PageSpeed Insights / CrUX for the origin and top URLs (p75 LCP, INP, CLS). No field data → say so; lab only.
   - Lab: `npx lighthouse <url> --preset=perf --form-factor=mobile --output=json --output-path=./reports/lh-before.json` (or Chrome DevTools Performance panel with 4× CPU throttle).
   - A11y: `npx @axe-core/cli <url> --save reports/axe-before.json`, then a 5-minute keyboard pass (Tab through, every control reachable, focus visible, no trap).
   - Bundle: `ANALYZE=true next build` with `@next/bundle-analyzer`, or `npx vite-bundle-visualizer`.
3. **Rank by impact**: CWV failing in the field > a11y blockers (keyboard, names, contrast) > lab perf > code quality.
4. **Build/fix with these defaults** (`references/react-nextjs-patterns.md`):
   - Server Components by default; `"use client"` only on interactive leaves. Keep client bundles small.
   - Data fetched on the server, in parallel (`Promise.all`), streamed with `<Suspense>` boundaries.
   - Images: `next/image` with explicit `width`/`height` or `fill` + sized parent; LCP image gets `priority` (or `fetchPriority="high"`), never lazy.
   - Fonts: `next/font` (self-hosted, `display: swap`, size-adjusted fallback) — removes layout shift and third-party requests.
   - Forms: native `<form>` + Server Actions / `useActionState`; labels tied to inputs; errors in text, linked by `aria-describedby`.
   - Loading: one `<Spinner>` component (with visually hidden "Loading…" text and `role="status"`) used for every loading state — buttons, `loading.tsx`, async panels. Reserve space so it doesn't shift layout.
   - Mobile-first CSS: base styles for small screens, `min-width` media/container queries up. Touch targets ≥ 24×24 px (aim 44×44).
   - Semantic HTML first (`button`, `a`, `nav`, `main`, headings in order); ARIA only to fill gaps.
5. **INP work**: find long tasks in the Performance panel; break up work (`startTransition`, `useDeferredValue`, yield with `scheduler.yield()` where supported), avoid re-rendering large lists (virtualize > 200 rows), move heavy work off the main thread, debounce input handlers. Check third-party scripts first — they are the usual cause.
6. **Tests**: Vitest + Testing Library for component logic (query by role/label, not test IDs); Playwright for flows, with `@axe-core/playwright` on each key page; optional Vitest browser mode for real-browser component tests.
7. **Re-measure** with the same commands and settings; compare before/after.
8. **Show on localhost** (`npm run build && npm start`) and get approval before any deploy. Report deploys as bullets (what, where, version, what's left).

## Quality bar

- [ ] LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at p75 (field), or lab equivalents with TBT < 200 ms on mobile preset
- [ ] Lighthouse mobile: Performance ≥ 90 on key pages, Accessibility ≥ 95, Best Practices ≥ 95
- [ ] axe: 0 violations on key pages and states (open menu, modal, error form)
- [ ] WCAG 2.2 AA: 1.4.3 contrast 4.5:1 text / 3:1 large & UI (1.4.11); 2.1.1 keyboard; 2.4.7 focus visible; 2.4.11 focus not obscured by sticky bars; 2.5.8 targets ≥ 24 px; 2.5.7 drag has a click alternative; 3.3.7 no re-entering data; 3.3.8 accessible login; 3.2.6 help in consistent place
- [ ] 1.4.10 reflow: no horizontal scroll at 320 CSS px; 1.4.4 text zoom 200 % works
- [ ] `prefers-reduced-motion` respected; no autoplay motion > 5 s without pause
- [ ] Every image has meaningful `alt` or `alt=""`; every icon button has an accessible name
- [ ] One spinner pattern for all loading; no layout shift when it appears
- [ ] JS shipped to the client on landing pages: justified line by line (target < 200 KB compressed for marketing pages)
- [ ] TypeScript strict, no `any` in new code, ESLint (incl. `eslint-plugin-jsx-a11y`, React Hooks rules) clean
- [ ] Tests pass in CI; E2E covers the main flow on a mobile viewport

## Common mistakes

- **Lazy-loading the hero image.** LCP gets later by seconds. Fix: `priority`/`fetchPriority="high"`, preload, right-sized AVIF/WebP.
- **Whole page marked `"use client"`.** Ships the tree to the browser; slower LCP and INP. Fix: push `"use client"` to the smallest interactive component.
- **Optimising lab scores while field INP fails.** Lighthouse can't measure INP. Fix: use field data (CrUX/RUM with `web-vitals` `onINP` attribution) and the Performance panel on real interactions.
- **`div onClick` buttons.** Not focusable, no role, no Enter/Space. Fix: `<button type="button">`.
- **`outline: none` without replacement.** Fails 2.4.7. Fix: `:focus-visible` ring with 3:1 contrast.
- **Sticky header covering focused fields.** Fails 2.4.11. Fix: `scroll-padding-top` equal to header height.
- **Skeletons here, spinners there, nothing elsewhere.** Inconsistent and shifty. Fix: one spinner component, space reserved.
- **Tag managers loading 10 third-party scripts.** Biggest INP and TBT cost. Fix: audit, remove, load with `next/script strategy="lazyOnload"` or server-side.
- **Images without dimensions, late-injected banners, web fonts swapping.** CLS. Fix: dimensions/aspect-ratio, reserved slots, `next/font`.
- **Testing by implementation detail.** Tests break on refactor. Fix: Testing Library queries by role/name.
- **Overlay "accessibility widgets".** Don't fix code-level failures. Fix the source.

## Verify before done

Show:
1. Before/after Lighthouse JSON summaries (Performance, Accessibility, LCP, TBT, CLS) for each key URL, same settings.
2. axe output: 0 violations; list of manual checks done (keyboard, screen reader — VoiceOver or NVDA — on the main flow, 200 % zoom, 320 px reflow).
3. `npx tsc --noEmit && npm run lint && npx vitest run && npx playwright test` all green.
4. Screenshots at 360 px, 768 px, 1280 px of each changed page.
5. If field data exists: note that CrUX updates over 28 days; schedule a re-check.

## Handover

- Changed files list and PR description with before/after numbers
- `reports/` folder: Lighthouse and axe before/after
- Performance budget (`budget.json` or CI thresholds) and how to run checks
- Known remaining issues ranked, with effort estimate in hours (not cost)
- `MEMORY.md` updated

## Examples

1. "Our homepage is slow on mobile and PageSpeed says LCP is 5 seconds — fix it." → baseline, find LCP element, fix image priority/size, fonts, render-blocking JS; before/after report.
2. "Build an accessible modal, combobox and tabs set for our Next.js design system." → components on React Aria/Radix, keyboard maps per WAI-ARIA APG, tests with Testing Library + axe.
3. "We got an accessibility complaint — audit the checkout and fix it to WCAG 2.2 AA." → axe + manual audit, issues by SC, fixes, conformance notes.
4. "INP is 450 ms on our product listing page." → Performance trace, long-task breakdown, virtualize list, defer filters with transitions, third-party audit.

## References

- `references/performance.md` — Core Web Vitals method, tools, fixes per metric; read at steps 2 and 5.
- `references/accessibility.md` — WCAG 2.2 AA checklist with tests, component patterns; read at steps 2 and 4.
- `references/react-nextjs-patterns.md` — React 19 / Next.js 16 patterns, testing setup; read at step 4.
- `references/sources.md` — all URLs.
