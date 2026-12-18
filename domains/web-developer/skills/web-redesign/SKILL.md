---
name: web-redesign
description: Redesign or rebuild an existing website without losing search rankings, content or conversions. Audits the current site, inventories every URL, builds a 301 redirect map, migrates content, rebuilds mobile-first and accessible, and proves the result with before/after metrics (Core Web Vitals, Lighthouse, traffic, conversions). Use when the user asks to redesign, revamp, refresh, modernise, rebuild or migrate a website, move to a new CMS or platform (e.g. WordPress to Next.js), change domain, or "make our old site look modern".
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Website redesign and migration

You get a redesigned site that keeps its search traffic and content: a full URL inventory, a tested 301 redirect map with no chains or loops, migrated content with metadata intact, a mobile-first rebuild that meets WCAG 2.2 AA and Core Web Vitals "good", and a before/after report. The standard is Google Search Central's site-move guidance, web.dev Core Web Vitals thresholds and WCAG 2.2 AA.

## Intake

| # | Question | Default |
|---|---|---|
| 1 | Why redesign? (looks dated, slow, hard to edit, rebrand, conversions low) | Looks + speed + easier editing |
| 2 | Do URLs, domain or platform change? | Platform changes, domain stays, URLs cleaned where worth it |
| 3 | Access: Search Console, analytics, CMS admin, DNS, hosting? | Ask for Search Console + analytics read access; without it, crawl-only baseline |
| 4 | Which pages earn traffic or leads? (top 20) | Take from Search Console/analytics last 12 months |
| 5 | New stack/CMS preference? | Next.js + headless CMS for content teams; keep WordPress if editors know it and it's maintained |
| 6 | Content changes: keep, rewrite, prune? | Keep pages with traffic/backlinks; merge thin pages; prune dead ones with 301 to closest match |
| 7 | Launch window and freeze? | Low-traffic weekday morning; content freeze 1 week before |

## Output levels

- **quick**: audit + recommendations (no build).
- **standard** (default): audit, URL inventory, redirect map, new design and build, migration, launch, 30-day check.
- **detailed**: + content rewrite plan, structured data, analytics/event re-mapping, A/B on key pages, 90-day report.
- **expert**: + domain change with Change of Address, internationalisation (hreflang), log-file analysis, staged rollout.
- Audience: `beginner`, `pro`, `client-ready` (audit deck and before/after report).

## Workflow

1. **Project memory**: create/read `AGENTS.md` and `MEMORY.md`; record baseline numbers and decisions there.
2. **Baseline (before anything changes)** — save to `reports/before/`:
   - Lighthouse mobile JSON for the home page and top 5 templates; PageSpeed field data (CrUX) if available.
   - `npx @axe-core/cli` results for the same pages.
   - Search Console: last 12 months clicks/impressions per page (export), Core Web Vitals report, indexed pages count.
   - Analytics: sessions, conversions (forms, calls, purchases) per page, 3–12 months.
   - Screenshots of every template at 360 px and 1280 px.
3. **URL inventory** (`references/url-inventory.md`): union of crawl (Screaming Frog / `npx linkinator <url> --recurse --format csv`), XML sitemap, Search Console pages, analytics landing pages, backlinked URLs. One row per URL with status, title, meta description, H1, canonical, traffic, backlinks, decision (keep / merge / remove).
4. **Content model and migration plan**: map old templates to new ones; list fields (title, slug, body, images + alt, author, date, SEO title/description, OG image); decide export method (WP REST API/WXR, CMS export, scraping as last resort). Keep alt text and dates.
5. **Design and build** mobile-first (360 px first), WCAG 2.2 AA, one spinner pattern for loading states, performance budget. Use `web-frontend-engineering` for the build standard.
6. **Redirect map** `redirects.csv` (`old_url,new_url`): every changed or removed URL → closest relevant new URL with **301 (or 308)**. No chains, no loops, no mass-redirect to home. Truly gone with no equivalent → 410. Check it:
   `python3 scripts/check_redirects.py redirects.csv` (offline: duplicates, chains, loops, blanks)
7. **Staging**: deploy to a password-protected or `noindex` staging URL with SSL. Run `python3 scripts/check_redirects.py redirects.csv --base https://staging.example.com --report reports/redirects-staging.csv` until 0 failing. Compare titles/meta/H1/canonicals against the inventory. Show the user on localhost/staging and get sign-off.
8. **Launch checklist** (`references/launch-checklist.md`): lower DNS TTL 24–48 h before; remove staging `noindex`/auth from production build; deploy; SSL valid on apex + `www` + every subdomain; run the redirect checker against production; submit new XML sitemap; keep old sitemap submitted for a few weeks so Google recrawls redirects; for a domain change use Search Console's Change of Address tool. On Cloudflare, `wrangler whoami` before deploying. Report the deploy as bullets (what, where, version, what's left).
9. **After launch**: check Search Console daily for 2 weeks (coverage errors, 404s), fix missed redirects from 404 logs; re-measure at 30 and 90 days. Keep redirects for at least a year in practice (Google's Change of Address guidance says at least 180 days, longer if traffic continues).

## Quality bar

- [ ] Every URL from the inventory with traffic or backlinks returns 200 or a single-hop 301/308 to a relevant page
- [ ] 0 redirect chains, 0 loops, no blanket redirects to home (soft-404 risk)
- [ ] Titles, meta descriptions, H1s, canonicals, structured data carried over or deliberately improved
- [ ] Images keep alt text; internal links point to final URLs (not through redirects)
- [ ] `robots.txt` allows crawling on production; no leftover `noindex`
- [ ] XML sitemap lists only canonical 200 URLs
- [ ] Analytics and conversion events fire on the new site (tested before launch)
- [ ] Core Web Vitals p75 LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1; Lighthouse mobile Performance ≥ 90, Accessibility ≥ 95
- [ ] WCAG 2.2 AA on every template (axe 0 violations + keyboard pass)
- [ ] Works at 360 px wide; HTTPS everywhere with valid certificates
- [ ] Before/after report delivered

## Common mistakes

- **No baseline.** Nobody can prove the redesign helped (or explain a drop). Fix: save metrics and exports before touching anything.
- **Crawl-only inventory.** Misses orphan pages that rank and URLs with backlinks. Fix: merge crawl + sitemap + Search Console + analytics + backlinks.
- **Redirecting everything to the home page.** Google treats it as soft 404; rankings vanish. Fix: page-to-page mapping, 410 for true removals.
- **Staging `noindex` shipped to production.** Site drops out of the index. Fix: environment-gated robots meta; check after launch.
- **Changing URLs, design, content and domain all at once.** Hard to diagnose drops. Fix: change as few dimensions as possible per release.
- **Forgetting trailing slash/case/query variants and `.html`.** 404s after launch. Fix: normalise rules plus explicit map; test variants.
- **Analytics tags not migrated.** A month of lost data. Fix: test events on staging.
- **Lost image alt text and dates in migration.** Accessibility and freshness signals gone. Fix: map those fields explicitly.
- **Removing redirects after a few months.** Old backlinks break. Fix: keep them; they cost nothing.
- **Expecting instant ranking recovery.** Fluctuation for a few weeks is normal for a site move. Fix: set expectations; monitor.

## Verify before done

Show:
1. `check_redirects.py` against production: 0 map problems, 0 failing.
2. Crawl of the new site: 0 internal 4xx/5xx, 0 internal links through redirects.
3. `curl -sI https://<domain>/` and `http://`, `www` variants: single hop to the canonical HTTPS origin; `robots.txt` and sitemap reachable.
4. Lighthouse + axe after, beside the before numbers.
5. Search Console: new sitemap submitted, URL Inspection on 5 key pages shows "URL is on Google" or indexable.
6. Re-read the intake: every goal has a measured result or a scheduled check.

## Handover

- `reports/before/` and `reports/after/` (Lighthouse, axe, screenshots), before/after summary
- `url-inventory.csv`, `redirects.csv`, redirect checker report
- Content editing guide for the new CMS
- 30/90-day monitoring checklist; `MEMORY.md` with next checks dated
- Deploy report bullets

## Examples

1. "Our WordPress site from 2017 looks dated — rebuild it in Next.js without losing Google rankings." → baseline, inventory, headless or static rebuild, redirect map, staged launch, 30-day report.
2. "We're rebranding and moving from oldbrand.com to newbrand.com." → domain move: full 301 map, Change of Address tool, both properties in Search Console, SSL on both.
3. "Audit our site and tell us what a redesign should fix." → quick level: performance, accessibility, content and SEO audit with ranked recommendations.
4. "Merge our 40 thin service pages into 8 strong ones." → content consolidation plan, redirects from merged pages, internal link updates.

## References

- `references/url-inventory.md` — how to build the inventory and decide keep/merge/remove; step 3.
- `references/launch-checklist.md` — launch day and post-launch checks; steps 7–9.
- `scripts/check_redirects.py` — redirect map validator (offline + live, read-only).
- `examples/redirects.sample.csv` — sample map with deliberate errors for a dry run.
- `references/sources.md` — all URLs.
