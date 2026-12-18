# <brand> website: agent guide

Permanent facts about this project. Every agent reads this first, then `MEMORY.md`.
Change this file rarely. Current state and next steps go in `MEMORY.md`.

## What this is
A business website for <brand>: <one line on what the business does and who visits the site>.
Pages: Home, About, Services, <page 4>, Contact (max 5).

## Stack
- Next.js (App Router, TypeScript, `src/` dir), current major: check `package.json`
- Tailwind CSS
- Node.js: the active LTS line (check nodejs.org/en/about/previous-releases); pin it in `.nvmrc` at scaffold time
- Contact form: Server Action + server-side validation (zod) + spam protection (<Turnstile | honeypot>) + email via <provider> (`EMAIL_API_KEY`)
- Analytics: <Plausible | Umami | GA4 with Consent Mode> (`NEXT_PUBLIC_ANALYTICS_ID`)
- Hosting: <Coolify | Cloudflare | Vercel>, domain <domain>

## Commands
```bash
npm install          # install dependencies
npm run dev          # local dev server on http://localhost:3000
npm run lint         # ESLint
npm run build        # production build; must pass before any deploy
npm run start        # serve the production build locally
```

## Layout
```
src/app/             # routes: page.tsx per page, layout.tsx, sitemap.ts, robots.ts
src/components/      # UI components; one shared <Spinner /> for every loading state
src/lib/             # helpers: email, validation, analytics
public/              # images, favicon, og-image
.claude/skills/      # Fruit Labs skills installed for this project
```

## Environment variables
Names only. Values live in `.env.local` (never committed) and in the host's env settings.
- `EMAIL_API_KEY`, `CONTACT_TO_EMAIL`
- `TURNSTILE_SECRET_KEY`, `NEXT_PUBLIC_TURNSTILE_SITE_KEY` (if Turnstile)
- `NEXT_PUBLIC_ANALYTICS_ID`
- `NEXT_PUBLIC_SITE_URL` (canonical URLs, sitemap, Open Graph)

## Conventions
- **Mobile-first.** Write base styles for small screens, add `sm:`/`md:`/`lg:` upwards. Test at 360 px first.
- **Loading states use the shared spinner**, everywhere. No skeletons, no ad-hoc loaders.
- Images through `next/image` with width/height or `fill` + `sizes`. Fonts through `next/font`.
- One `<h1>` per page, a unique `<title>` and meta description per page, `alt` text on every meaningful image.
- Forms: visible labels, errors announced to screen readers, submit button disabled with a spinner while sending.
- No secrets in code, `AGENTS.md` or `MEMORY.md`. Name the env var instead.

## Before done (show the proof)
- `npm run lint` and `npm run build` pass.
- Lighthouse (mobile) on every page: Performance ≥ 90, Accessibility ≥ 95, Best Practices ≥ 95, SEO ≥ 95.
- Core Web Vitals targets: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- WCAG 2.2 AA basics: keyboard-only walk-through, visible focus, contrast 4.5:1 for text, targets ≥ 24×24 px.
- A real contact-form submission arrives in the inbox; a spam-like one is rejected.
- Analytics records a page view (after consent, where consent is required).

## Deploy rules
1. Show the change on `http://localhost:3000` (or a preview URL) and get the user's approval. **No approval, no deploy.**
2. Cloudflare: run `wrangler whoami` first and confirm it is the right account.
3. Coolify: any database is its own standalone resource, not part of a docker compose stack.
4. Every domain and subdomain gets SSL (HTTPS only, HTTP redirects to HTTPS).
5. After deploying, check the live URL, then report as a **bulleted list, never a table**:
   - what was deployed
   - where (environment and URL)
   - version or commit
   - what's left to do

## Gotchas
- <add project-specific traps here as you hit them>
