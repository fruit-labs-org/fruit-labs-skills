---
name: web-business-website
description: Builds a small-business or company website of up to 5 pages (home, about, services, work/portfolio, contact) with a spam-protected contact form that really delivers email, privacy-friendly analytics, local SEO and SSL on the client's domain. Use when the user asks for a business website, company site, small business site, brochure site, "website for my clinic/firm/shop/agency", a site with a contact form and Google Analytics, or to rebuild a few-page site. Covers sitemap, copy, Next.js or Astro build, consent, WCAG 2.2 AA, Core Web Vitals, localhost demo, approval-gated deploy and handover.
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Business website (up to 5 pages)

You get a small, fast, credible company website: up to 5 pages, a contact form that verifies humans on the server and lands in the owner's inbox, analytics that respect consent, local-SEO markup, and HTTPS on the client's domain. It meets WCAG 2.2 AA and Core Web Vitals "good" (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1), and the owner can update text without a developer if they asked for that.

## Intake

Skip anything the brief answers. Defaults let you proceed on "you decide".

1. **Pages?** Default: Home, About, Services, Work (or Testimonials), Contact. More than 5 or a blog → use `web-cms-website`.
2. **Who edits content after launch?** Default: developer edits Markdown/MDX in the repo. If the owner must edit → Git-based CMS (e.g. Keystatic/Decap) or switch to `web-cms-website`.
3. **Contact form destination and fields?** Default: name, email, phone (optional), message, consent checkbox; email to the owner + stored row; auto-reply to the visitor off by default.
4. **Physical location(s) served?** Default: one address → `LocalBusiness` JSON-LD + Google Business Profile link; service-area business → no street address shown.
5. **Analytics and ads?** Default: cookieless analytics; GA4 + Consent Mode v2 only if they run Google Ads.
6. **Domain, DNS and email ownership?** Default: the client owns the domain registrar account; we only get DNS access. Existing MX records are never touched.
7. **Languages?** Default: one; multi-language adds `hreflang` and doubles copy work.

## Output levels

| Level | Produces |
|---|---|
| `quick` | 3 pages (Home, Services, Contact), template styling, working form, deployed |
| `standard` (default) | 5 pages, custom styling from brand, contact form + email + storage, analytics, sitemap, JSON-LD, legal pages, Lighthouse/a11y proof |
| `detailed` | Standard + owner-editable content, service sub-sections, testimonials, Google Business Profile checklist, 301 map from old site |
| `expert` | Detailed + multi-language, structured content model, CI with performance/a11y budgets, uptime monitoring |

Audience switch: `beginner`, `pro`, `client-ready` (handover pack, owner guide with screenshots, no jargon).

## Workflow

1. **Project memory.** Create/read `AGENTS.md` (stack, commands, host, Cloudflare/Coolify account name, env var names), `MEMORY.md` (state, next steps), `CLAUDE.md` = `@AGENTS.md`. Update `MEMORY.md` after each step.
2. **Sitemap + content inventory.** One line per page: goal, primary CTA, sections. Collect real content (services, photos, testimonials with permission, licences/registrations). Missing content is the #1 schedule risk: list it in `MEMORY.md` under "Waiting on client".
3. **Stack decision.**
   - Content-only, developer-edited → **Astro 6** static + one server endpoint for the form.
   - Will grow into an app, needs auth later, or the team is React-first → **Next.js 16** App Router, static pages + a Server Action or Route Handler for the form.
   - Owner wants WordPress specifically → use `web-cms-website`.
   Use Node 24 LTS locally and in CI.
4. **Layout system.** Mobile-first at 360 px. Shared header (logo, ≤ 5 nav items, phone CTA on mobile), footer (address, hours, legal links). Skip link "Skip to content" as the first focusable element.
5. **Contact form** (see `references/contact-form.md` for a complete handler):
   - Server-side schema validation (Zod), honeypot, Cloudflare Turnstile verified with `siteverify`, rate limit.
   - Store the submission (Postgres table or KV), then send email from `forms@<domain>` through a transactional provider; `Reply-To` = visitor.
   - SPF, DKIM and DMARC on the sending domain; don't break existing mail records.
   - Spinner on the submit button while sending; success/error in an `aria-live` region; errors linked to fields.
6. **Local SEO.** Unique title/description per page, `LocalBusiness` (or a subtype like `Dentist`, `LegalService`) JSON-LD with name, address, phone, `openingHoursSpecification`, `sameAs`. NAP (name, address, phone) identical everywhere. `sitemap.xml`, `robots.txt`, canonical URLs.
7. **Analytics and consent.** Cookieless by default. If GA4/Ads: consent banner + Consent Mode v2 defaults `denied`, conversion event `generate_lead` on form success only. See `references/analytics-and-consent.md`.
8. **Legal pages.** Privacy notice (what the form collects, where it goes, retention), terms/imprint where required. Give structure; the client's adviser approves the text.
9. **Localhost demo.** `npm run build && npm run preview` (Astro) / `next build && next start`. Send the URL and 360/1280 px screenshots of every page. **Wait for approval.**
10. **Verify** (section below), then **deploy after approval**: `npx wrangler whoami` before any Cloudflare deploy; on Coolify, the database is a standalone resource and the app gets the internal connection URL as an env var. Connect apex + `www`, confirm SSL and HTTP→HTTPS.
11. **Redirects from an old site.** If replacing a site, crawl the old URLs and add 301s for every one that had traffic (see `web-redesign`).
12. **Report** as a bulleted list: what, where (URL, environment), version/commit, what's left. Update `MEMORY.md`.

## Quality bar

- [ ] ≤ 5 pages, each with one clear CTA; phone number is a `tel:` link on mobile
- [ ] CWV good at p75 (or Lighthouse mobile lab ≥ 90 Performance as a proxy before traffic exists)
- [ ] Lighthouse mobile Accessibility 100, SEO 100, Best Practices ≥ 95 on every page
- [ ] WCAG 2.2 AA: contrast 4.5:1, keyboard access, visible focus not obscured by sticky header (2.4.11), targets ≥ 24 px (2.5.8), labelled fields, errors announced, skip link
- [ ] Form: server-side validation, Turnstile verified server-side, honeypot, rate limit, stored + emailed, lands in inbox (not spam) for Gmail and Outlook test accounts
- [ ] Sending domain passes SPF and DKIM, has a DMARC record; existing MX untouched
- [ ] `LocalBusiness` JSON-LD validates in Google Rich Results Test / Schema.org validator
- [ ] No analytics/ads cookies before consent where consent is required; reject is one click
- [ ] HTTPS on apex and `www`, single canonical host, HSTS once stable
- [ ] OWASP basics for the form endpoint: input validation, output encoding in the email, no secrets in client bundle, security headers (CSP, `X-Content-Type-Options`, `Referrer-Policy`, `frame-ancestors`)
- [ ] Privacy notice linked from the form and footer

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| Client's company email stops working after launch | Agent replaced DNS zone or MX while pointing the domain | Export the zone first; change only A/AAAA/CNAME for web; leave MX/SPF of the mail provider |
| Form mails go to spam or vanish | Sent "from" the visitor's address (spoofing) or from an unauthenticated domain | From = `forms@<domain>` with DKIM, `Reply-To` = visitor |
| SPF breaks after adding the mail provider | Two SPF TXT records | Merge into one `v=spf1 … ~all` record; stay under 10 DNS lookups |
| Bot spam within days | Turnstile widget added, token never checked | `siteverify` on the server, reject on `success: false` |
| Site "launched" but nobody saw it | Deploy before demo | Localhost demo + screenshots, explicit approval |
| Rankings drop after replacing an old site | Old URLs 404 | 301 map for every indexed URL; resubmit sitemap |
| Stock-photo feel, low trust | No real photos or testimonials | Ask early; one real team photo beats ten stock images |
| Mobile menu traps keyboard users | Custom JS menu without focus management | Use a `<button aria-expanded>` toggle, close on Escape, return focus |
| Loading indicators inconsistent | Mixed skeletons, text, nothing | One spinner component used for every async action |

## Verify before done

Show proof in the chat:
1. Build passes; `python3 scripts/static_site_check.py <build-dir>` → 0 errors (for Next.js server output, run it on the exported pages or crawl the preview).
2. Lighthouse mobile scores for every page (table or list).
3. `npx @axe-core/cli <each page URL>` → 0 violations, plus a keyboard-only pass on the menu and form.
4. Form test: real submission arrives in a Gmail inbox with DKIM=pass, SPF=pass in "Show original"; a request without a valid token gets HTTP 400; 6 rapid submissions trigger the rate limit.
5. Rich Results Test passes for `LocalBusiness`.
6. Post-deploy: `curl -sI https://<domain>` (200), `curl -sI http://<domain>` (redirect), `curl -sI https://www.<domain>` (redirect to canonical or 200 canonical).
7. `dig MX <domain> +short` unchanged from the pre-launch export.

## Handover

- Repo with `AGENTS.md`, `MEMORY.md`, `CLAUDE.md`, `README.md` (run, edit content, deploy)
- Owner guide: how to change text/images, where form submissions go, how to export them
- Env var names and where set: `TURNSTILE_SECRET_KEY`, `EMAIL_API_KEY`, `CONTACT_TO`, `DATABASE_URL`
- DNS record list (before/after), SSL status, analytics access granted to the owner's account (owner is admin, not us)
- Deploy report bullets: what, where, version, what's left

## Examples

1. "Build a 5-page website for my physiotherapy clinic with a booking enquiry form and Google Analytics." → Astro site, `MedicalClinic`/`Physiotherapy` JSON-LD, enquiry form with Turnstile + email, GA4 with Consent Mode v2, localhost demo, deploy after OK.
2. "Our agency site is old WordPress; rebuild it as a fast 4-page site and keep our Google rankings." → Next.js static site, 301 map from crawl of the old URLs, forms re-wired, ranking-safe launch checklist.
3. "Simple site for my accounting firm: home, services, about, contact. Client-ready." → Standard level with handover pack, owner guide and bulleted deploy report.
4. "Add a contact form that actually emails me and stops spam to my existing site." → Just step 5: endpoint, Turnstile, DKIM/SPF/DMARC check, inbox proof.

## References

- `references/contact-form.md` — complete Next.js and Astro form handlers, DB table, email auth records. Read at step 5.
- `references/analytics-and-consent.md` — cookieless vs GA4, Consent Mode v2 snippet, event plan. Read at step 7.
- `references/local-seo-and-launch.md` — JSON-LD template, DNS/SSL launch checklist, security headers. Read at steps 6 and 10.
- `references/sources.md` — URLs this skill relies on.
- `scripts/static_site_check.py` — read-only checker for built HTML (titles, meta, alt, broken internal links).
