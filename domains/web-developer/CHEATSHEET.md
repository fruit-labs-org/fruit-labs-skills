# Web developer cheat sheet (2026-12)

## Every project
- Root files: `AGENTS.md` (stack, commands, host + account, env var names), `MEMORY.md` (goal, done, next steps, decisions + why), `CLAUDE.md` = `@AGENTS.md`. Update `MEMORY.md` after each meaningful step.
- Mobile-first: build at 360 px, test at 320 px (no horizontal scroll), then widen.
- Show UI changes on localhost (plus phone and desktop screenshots) before any deploy. Deploy only after explicit approval.
- Deploy report = bulleted list (what, where/URL, version/commit, what's left). Never a table.
- Secrets only in env vars; never in the repo, client bundle, `AGENTS.md` or `MEMORY.md`.
- One spinner component for every loading state (buttons, lists, pages). Be consistent.

## Versions to start from (check before use)
- Node 24 LTS. Next.js 16.x (App Router, Turbopack default, `proxy.ts` replaces `middleware.ts`, async `params`/`cookies()`/`headers()`). React 19.2.
- Astro 6 for content sites (Node 18/20 dropped). Tailwind CSS v4.
- Payload 3 stable (4 in beta), WordPress 7.0, Strapi 5, Postgres.

## Performance (Core Web Vitals, p75)
- LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1. Poor: > 4 s / > 500 ms / > 0.25.
- LCP image: AVIF/WebP, explicit size, `fetchpriority="high"`, never lazy. Lazy-load below the fold.
- Width/height on all media; self-host fonts, `font-display: swap`, matched fallback metrics.
- Third-party widgets (chat, maps, video) load on interaction behind a facade.

## Accessibility (WCAG 2.2 AA)
- Contrast 4.5:1 text, 3:1 large text and UI boundaries. One H1, ordered headings, landmarks, skip link.
- Every field has a `<label>`; errors in text, linked with `aria-describedby`, announced via `aria-live`.
- Keyboard: everything reachable, focus visible and not hidden by sticky headers (2.4.11).
- Targets ≥ 24×24 px (2.5.8); drag actions have a click alternative (2.5.7); no puzzle-only login (3.3.8).
- Respect `prefers-reduced-motion`. Run axe + a manual keyboard pass; automation finds only part.

## Security (OWASP Top 10 2025)
- A01 Access control: deny by default, enforce on the server, test as anonymous and each role.
- A02 Misconfiguration: debug off, security headers (CSP, nosniff, Referrer-Policy, frame-ancestors), HSTS once HTTPS is stable.
- A03 Supply chain: lockfile, Renovate/Dependabot, `npm audit`, minimal dependencies and plugins.
- Validate input server-side with a schema (Zod/Pydantic); parameterised SQL; escape output.
- Forms: honeypot + Cloudflare Turnstile verified via `siteverify` on the server + rate limit.

## Email from websites
- Send from your own domain via a transactional provider; `Reply-To` = visitor.
- SPF (one record) + DKIM + DMARC. Never touch existing MX records when moving a site.

## Analytics and consent
- Default to cookieless analytics. GA4/Ads in EEA/UK → Consent Mode v2, all four signals default `denied`.
- Fire conversions on server-confirmed success, not on button clicks.

## Payments
- Hosted checkout (Stripe Checkout/Elements) keeps you in PCI SAQ A scope; control your site's scripts.
- Prices from the DB, integers in minor units. Webhooks: raw body + signature check, dedupe by event ID, return 2xx fast.
- Idempotency keys on create/refund calls. Fulfil from webhooks, never from the success page.

## Hosting and deploy
- Cloudflare: `npx wrangler whoami` before every deploy; confirm the account.
- Coolify: databases (Postgres/Redis) are standalone resources, not services inside the app's docker-compose.
- SSL on every domain (apex, `www`, admin, API); HTTP → HTTPS redirect; one canonical host.
- Back up databases nightly and test a restore before launch.

## Done means proven
- Build passes, tests pass, Lighthouse mobile scores and axe results shown, form/payment tested end to end, `curl -sI` on the live URL shows 200 + HTTPS.
