---
name: web-landing-page
description: Builds a fast, mobile-first, conversion-focused landing page or single-page website, from copy structure to deploy with SSL. Use when the user asks for a landing page, one-page site, product launch page, waitlist or coming-soon page, lead-capture page, "make me a website for my app", a link-in-bio page or a marketing page. Covers section structure, copy, Astro or Next.js static export, forms, SEO and Open Graph, analytics with consent, WCAG 2.2 AA, Core Web Vitals, localhost preview before deploy and a bulleted deploy report.
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Landing page / single-page site

You get one fast, accessible, mobile-first page that does one job: get the visitor to take one action (sign up, book, buy, download, call). It ships as static HTML on a CDN with SSL, scores green on Core Web Vitals (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at p75), meets WCAG 2.2 AA, and is shown to the user on localhost before anything is deployed.

## Intake

Ask only what is not already in the brief. Each has a default so you can proceed on "you decide".

1. **The one action** the page must drive? Default: email capture into a waitlist form.
2. **Audience and offer in one sentence** (who, pain, promise)? Default: draft it from the product description and show it for approval.
3. **Brand assets** (logo, colours, fonts, photos)? Default: a neutral system: one accent colour, system font stack or one variable font, no stock-photo people.
4. **Where does form data go?** Default: a server endpoint that emails the owner and stores the row (see `references/forms-and-analytics.md`); never a client-side-only form.
5. **Domain and host?** Default: Cloudflare Pages/Workers static assets on the user's domain, SSL automatic.
6. **Analytics?** Default: a cookieless tool (Plausible, Umami or Cloudflare Web Analytics) so no consent banner is needed; GA4 only with Consent Mode v2.
7. **Languages?** Default: one language, `lang` set correctly.

## Output levels

| Level | Produces |
|---|---|
| `quick` | One static HTML/CSS page (no framework), hero + 3 benefits + CTA + footer, deployed preview |
| `standard` (default) | Astro (or Next.js static export) project, 6–9 sections from the section map, working form, OG image, sitemap, analytics, Lighthouse/a11y proof |
| `detailed` | Standard + copy variants for hero/CTA, A/B-ready structure, FAQ schema, legal pages (privacy, imprint/terms) |
| `expert` | Detailed + experiment plan, event taxonomy, performance budget in CI, multi-language with `hreflang` |

Audience switch: `beginner` (explain each step, plain words), `pro` (terse, commands only), `client-ready` (handover doc, screenshots, no jargon).

## Workflow

1. **Project memory.** At the repo root create or read `AGENTS.md` (stack, commands, deploy target) and `MEMORY.md` (goal, done, next steps). Add `CLAUDE.md` with `@AGENTS.md`. Update `MEMORY.md` after every meaningful step.
2. **Copy first, layout second.** Write the page as a Markdown outline using the section map in `references/sections-and-copy.md` (hero → proof → problem → solution/benefits → how it works → social proof → FAQ → final CTA → footer). Get approval on the words before styling.
3. **Pick the stack** (decision guide):
   - Pure marketing page, no app → **Astro 6** (`npm create astro@latest`), zero JS by default. Node 22 or 24 LTS (Astro 6 dropped Node 18 and 20).
   - Page lives next to a Next.js app or will grow into one → **Next.js 16** with `output: 'export'` for a static build. Node 20.9+ (use Node 24 LTS).
   - One-off, no build step wanted → plain HTML + one CSS file.
4. **Build mobile-first.** Design at 360 px wide first, then widen. Use CSS `clamp()` for type, a 4/8 px spacing scale, a max content width around 65–75 characters for body text. Touch targets ≥ 24×24 CSS px (WCAG 2.5.8), better 44×44.
5. **Hero performance.** The hero image is usually the LCP element: serve AVIF/WebP, give explicit `width`/`height`, `fetchpriority="high"`, never `loading="lazy"` on it. Lazy-load everything below the fold. Self-host fonts, `font-display: swap`, preload only the one weight used above the fold.
6. **Form.** Server-side validation + spam protection (honeypot + Cloudflare Turnstile verified server-side via `siteverify`) + email delivery from an authenticated domain (SPF, DKIM, DMARC). Show a spinner on the submit button while sending, then a clear success or error message in an `aria-live` region. Details: `references/forms-and-analytics.md`.
7. **SEO and sharing.** Unique `<title>` (≤ 60 chars), meta description (≤ 160), canonical, Open Graph + Twitter card with a 1200×630 OG image, `sitemap.xml`, `robots.txt`, JSON-LD (`Organization` or `Product`, `FAQPage` only if the FAQ is visible).
8. **Analytics.** Cookieless by default. If GA4/ads pixels are required and EU/UK/EEA visitors are possible, implement a consent banner with Google Consent Mode v2 (`ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization` default `denied`). Track the one conversion event.
9. **Run locally and show the user.** `npm run build && npm run preview` (Astro) or `next build && npx serve out`. Share the localhost URL and phone-width screenshots. **Do not deploy until the user approves.**
10. **Check.** Run `python3 scripts/static_site_check.py dist` (or `out`), Lighthouse mobile, keyboard-only pass, and the Quality bar below.
11. **Deploy after approval.** Cloudflare: run `npx wrangler whoami` first and confirm the account is the right one, then `npx wrangler pages deploy dist` (or Workers static assets). Connect the custom domain, confirm SSL is active and HTTP redirects to HTTPS, both apex and `www`.
12. **Report** the deploy as a bulleted list (never a table): what, where (URL, environment), version/commit, what's left. Update `MEMORY.md`.

## Quality bar

- [ ] One primary CTA, visible above the fold at 360×640 and repeated at the end
- [ ] LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (PageSpeed Insights field data if available, else Lighthouse mobile lab)
- [ ] Lighthouse mobile: Performance ≥ 90, Accessibility 100, Best Practices ≥ 95, SEO 100
- [ ] WCAG 2.2 AA: text contrast ≥ 4.5:1 (large text 3:1), visible focus not obscured (2.4.11), target size ≥ 24 px (2.5.8), all images have `alt`, form fields have `<label>`, errors in text not colour only
- [ ] Works at 320 px width with no horizontal scroll; respects `prefers-reduced-motion`
- [ ] `<html lang>`, title, description, canonical, OG image render correctly in a share-debugger
- [ ] Form validates on the server, rejects bots (Turnstile `success: true` checked server-side), delivers to the inbox (not spam), shows spinner then result
- [ ] No third-party script loads before consent where consent is required
- [ ] HTTPS on apex and `www`, HTTP→HTTPS redirect, HSTS once stable
- [ ] Total JS on first load ≤ 100 KB compressed for a pure marketing page (budget, not a standard)
- [ ] Privacy notice linked from the footer and from the form

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Hero image lazy-loaded, LCP 4 s+ | Blanket `loading="lazy"` on all images | Eager + `fetchpriority="high"` on the LCP image only |
| CLS from fonts and images | No dimensions, late webfont swap | `width`/`height` on every image, `size-adjust`/fallback metrics, preload one font file |
| Form "works" but mail never arrives | Sending from an unauthenticated domain or a free-mailbox address | Send through a transactional provider on your domain with SPF + DKIM + DMARC, `Reply-To` = visitor |
| Spam floods the inbox in week one | Client-only CAPTCHA, token never verified | Verify Turnstile token server-side, add honeypot and rate limit per IP |
| GA4 fires before consent in the EU | Tag pasted into `<head>` | Consent Mode v2 defaults to `denied`, or use cookieless analytics |
| Deployed to the wrong Cloudflare account | Several accounts logged in over time | `wrangler whoami` before every deploy, name the account in `AGENTS.md` |
| Five CTAs competing | Stakeholders each add "their" button | One primary action; secondary links styled as text |
| Beautiful on desktop, broken on phone | Designed at 1440 px first | Build at 360 px first, test on a real phone |
| Shipped without the user seeing it | Agent deploys straight from the build | Localhost preview + screenshots, wait for approval |

## Verify before done

Show the output of each, in the chat:
1. `npm run build` succeeds with no warnings you haven't explained.
2. `python3 scripts/static_site_check.py <build-dir>` → 0 errors.
3. Lighthouse mobile run (`npx lighthouse <url> --preset=perf --form-factor=mobile` or PageSpeed Insights) with the four category scores.
4. Keyboard-only walk-through: Tab reaches every link/button/field in order, focus always visible.
5. Real form submission from the preview: spinner shows, success message shows, email arrives, a bot-like submission (no token) is rejected.
6. Screenshot at 360 px and 1280 px.
7. After deploy: `curl -sI https://<domain>` shows `200` and `strict-transport-security` (or note HSTS is pending); `curl -sI http://<domain>` redirects to HTTPS.

## Handover

- Repo with `AGENTS.md` (stack, commands, deploy target and account), `MEMORY.md`, `CLAUDE.md`
- `README.md`: how to edit copy and images, run locally, deploy
- Env var names only (`TURNSTILE_SECRET_KEY`, `EMAIL_API_KEY`, `CONTACT_TO`), where they are set
- Lighthouse and a11y results, screenshots
- Deploy report as bullets: what, URL, version/commit, what's left (DNS propagation, HSTS preload, analytics goals)

## Examples

1. "Make a landing page for my meal-planning app with a waitlist form." → Astro page, 7 sections, Turnstile-protected waitlist storing to the DB and emailing the owner, localhost preview, deploy after OK.
2. "I need a one-page site for my bakery: menu, hours, map, call button." → Static page with tap-to-call CTA, `LocalBusiness` JSON-LD with opening hours, lazy-loaded map behind a click (no third-party cookies before consent).
3. "Coming-soon page for our launch on Product Hunt, fast and pretty." → Quick level: single HTML file, countdown respecting reduced motion, OG image for sharing, deployed on Cloudflare after `wrangler whoami` check.
4. "Turn this Figma hero and copy doc into a landing page, client-ready." → Standard + client-ready handover with screenshots, scores and bulleted deploy report.

## References

- `references/sections-and-copy.md` — section map, hero formulas, CTA copy, proof patterns. Read at step 2.
- `references/performance-and-a11y.md` — CWV fixes, image/font recipes, WCAG 2.2 AA checks that matter on a landing page. Read at steps 4–5 and 10.
- `references/forms-and-analytics.md` — server endpoint, Turnstile, email auth, consent mode, cookieless analytics. Read at steps 6 and 8.
- `references/deploy.md` — Cloudflare/Coolify/Vercel deploy, SSL, redirects, deploy report template. Read at step 11.
- `references/sources.md` — all URLs this skill relies on.
- `scripts/static_site_check.py` — read-only checker for a built site folder.
