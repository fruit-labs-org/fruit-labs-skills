---
name: web-seo-audit
description: Runs a technical and on-page SEO audit of a website and returns a prioritised fix list. Covers Google Search Console (Page indexing report, URL Inspection, sitemaps), robots.txt vs noindex, canonicals, hreflang, Core Web Vitals (LCP, INP, CLS at p75), structured data against Google's current rich result gallery, titles, meta descriptions, headings and internal links. Use when the user asks for an "SEO audit", "site audit", "why isn't my page indexed", "SEO health check", "on-page SEO review", "fix my rankings", "check my Core Web Vitals", or a pre-launch or post-migration SEO check.
license: MIT
metadata:
  author: Fruit Labs
  domain: seo-and-content
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Web SEO audit

Produces an evidence-backed SEO audit: every finding names the URL(s), the proof (Search Console screenshot or export row, HTML line, field-data number), the impact and the fix, sorted into a prioritised list a developer can work through. The result meets Google Search Central documentation, Core Web Vitals "good" thresholds (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile) and only recommends structured data that Google currently supports.

## Intake
Ask only what changes the audit. Defaults in bold let you proceed when the user says "you decide".
1. **Site and scope**: which domain, and the whole site or a section? Default: **whole site, top 50 URLs by Search Console clicks plus the home page and every template type**.
2. **Access**: can you get Search Console (Full or Restricted user) and GA4 exports? Default: **ask the owner for exports (Performance 16 months, Page indexing, Core Web Vitals, Sitemaps); audit public signals only until they arrive**.
3. **Trigger**: routine check, traffic drop, migration, launch? Default: **routine check**. A drop changes the order: start with the Search Status Dashboard and the drop date.
4. **Market and languages**: one locale or several? Default: **single locale**; if several, run the hreflang section.
5. **Platform**: CMS/framework and who can change templates. Default: **assume a CMS with editable templates; mark fixes as content, template or server**.
6. **Output depth**: see Output levels. Default: **standard, client-ready**.

## Output levels
- **quick**: top 10 issues with fix, from public checks only (robots.txt, sitemap, 5 key templates through `scripts/onpage_check.py`, PageSpeed Insights field data).
- **standard** (default): full checklist in `references/audit-checklist.md` across indexing, crawl, CWV, structured data and on-page; prioritised fix list (P1–P3) with effort.
- **detailed**: standard plus per-template findings, internal link analysis (orphans, depth), log-file or crawl data if supplied, and a 90-day roadmap.
- **expert**: detailed plus migration/redirect mapping review, JavaScript rendering comparison (raw vs rendered HTML), crawl budget analysis for large sites, and a measurement plan to prove each fix.
- Audience: **beginner** explains each term in one line; **pro** is terse with evidence; **client-ready** leads with a one-page summary (what's wrong, business impact, what we'll do first) and moves evidence to an appendix.

## Workflow
1. **Context first.** Note the trigger and dates. For a drop, open the Google Search Status Dashboard (status.search.google.com) and compare incident dates with the drop before touching anything else. Record known site changes (releases, migrations, CMS updates).
2. **Collect evidence** into `/path/to/audit/evidence/`:
   - Search Console: Performance (pages, queries, countries, devices; last 16 months), Page indexing (each reason, example URLs), Sitemaps, Core Web Vitals (mobile and desktop), Enhancements/rich result reports, Manual actions, Security issues.
   - `https://<domain>/robots.txt`, each sitemap listed in it.
   - Saved HTML of the home page and one URL per template (`curl -sL -A "Mozilla/5.0" -o home.html https://<domain>/` run by the user or with their permission), plus the rendered HTML from URL Inspection > View crawled page.
3. **Indexing and crawl** (biggest wins usually live here):
   - Read every Page indexing reason. Decide per reason: intended (e.g. `URL marked 'noindex'` on search results pages) or a bug. Not every URL should be indexed.
   - `Crawled - currently not indexed` at scale = quality/duplication signal; `Discovered - currently not indexed` = crawl priority or capacity; `Duplicate, Google chose different canonical than user` = conflicting signals (internal links, sitemaps, redirects disagree with the canonical tag).
   - Use URL Inspection on 3–5 representative URLs per problem: compare Google-selected vs user-declared canonical, last crawl, rendered HTML.
   - robots.txt blocks crawling, not indexing. To remove a page use `noindex` (meta or `X-Robots-Tag`) and **leave it crawlable** so Google can see the tag.
   - Sitemaps: only canonical, indexable, 200-status URLs; accurate `lastmod`; matches what Search Console reports as submitted vs indexed.
4. **Canonicals and duplicates**: one absolute `rel=canonical` per page in `<head>`, self-referencing on canonical pages; parameters, trailing slashes, http/https and www/non-www all 301 to one version; internal links point at the canonical.
5. **hreflang** (multi-locale only): ISO 639-1 language (+ optional ISO 3166-1 alpha-2 region), self-reference, return links on every alternate, fully qualified URLs, `x-default` where there is a selector or redirecting home page. `en-UK` is invalid (use `en-GB`).
6. **Core Web Vitals**: use field data (CrUX via Search Console CWV report or PageSpeed Insights "Discover what your real users are experiencing"), not Lighthouse lab scores, to judge pass/fail. Group failing URLs by template; diagnose with lab tools. Thresholds and common fixes: `references/cwv-and-structured-data.md`.
7. **Structured data**: inventory JSON-LD per template; validate with the Rich Results Test and the Search Console enhancement reports; recommend only types in Google's current search gallery. FAQ rich results stopped showing in May 2026 and HowTo rich results were removed in 2023, so never sell those as a rich-result win.
8. **On-page**: run `python3 scripts/onpage_check.py evidence/*.html` (titles, descriptions, H1, heading order, canonical, robots meta, hreflang syntax, JSON-LD validity, alt attributes, generic anchors). Then judge by hand what a script can't: does the title match the query intent, is the H1 the page's promise, does the copy answer the query.
9. **Internal links**: important pages within 3 clicks of the home page; descriptive anchors; no orphan pages (in sitemap but not linked); no internal links to redirects or 404s. Use a crawler export if the user has one.
10. **Prioritise** with `references/fix-prioritisation.md`: P1 = blocks indexing or affects many money pages; P2 = clear gains on many URLs; P3 = hygiene. Each fix gets owner type (content/template/server), effort (S/M/L) and how we'll know it worked.
11. **Write the report** from `references/report-template.md` and the fix list as a CSV (`fix-list.csv`: id, priority, issue, urls, evidence, fix, owner, effort, success_metric).

## Quality bar
- [ ] Every finding has evidence (export row, screenshot, HTML line or field-data value) and example URLs.
- [ ] Indexing verdicts use Search Console's own reason names (Page indexing report).
- [ ] robots.txt is never recommended to deindex a page; `noindex` pages stay crawlable (Search Central robots.txt intro).
- [ ] CWV pass/fail judged on field data at p75 with LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (web.dev); lab data used only for diagnosis.
- [ ] Structured data recommendations are limited to types in Google's current search gallery and pass the Rich Results Test; markup matches visible content.
- [ ] hreflang uses valid ISO 639-1 / ISO 3166-1 alpha-2 codes, self-references and return links.
- [ ] One canonical per page, absolute URL, consistent with redirects, internal links and sitemap.
- [ ] `html lang` set and images that carry meaning have alt text (WCAG 2.2 SC 3.1.1, 1.1.1).
- [ ] No recommendation conflicts with Google spam policies (no cloaking, doorway pages, hidden text, link schemes).
- [ ] Fix list is sorted by priority with owner, effort and success metric.

## Common mistakes
- **Blocking a URL in robots.txt to remove it.** Google can't see the `noindex` and may index the bare URL from links. Fix: allow crawl, add `noindex`, remove from sitemap, then block later if crawl load matters.
- **Treating every "Not indexed" row as a bug.** Redirects, canonicalised alternates and noindexed filters are supposed to be there. Fix: classify each reason as intended or not before reporting.
- **Quoting Lighthouse scores as Core Web Vitals.** Lab runs miss real devices and interactions (INP needs real users). Fix: report CrUX/Search Console field data; use Lighthouse to find causes.
- **Selling FAQ/HowTo markup for rich results.** Neither shows in Google Search now. Fix: check the search gallery and the Search Central updates log on the day of the audit.
- **Canonical points one way, everything else points another.** Sitemap lists the parameter URL, internal links use the non-slash version. Google then picks its own canonical. Fix: align all signals.
- **Auditing only the home page.** Problems live in templates. Fix: one URL per template type, plus top pages by clicks.
- **Missing the timeline on a traffic drop.** Juniors start "fixing" titles while a core update or a release caused it. Fix: plot the drop date against the Search Status Dashboard and the site's change log first.
- **Title advice by character count alone.** Google truncates by pixel width and may rewrite titles. Fix: lead with the main term and the page's distinct promise; treat ~50–60 characters as a heuristic.
- **Copy-pasting a tool's 400-row "issues" export.** Clients drown and fix nothing. Fix: 10–20 prioritised fixes, rest in an appendix.

## Verify before done
Show the user:
1. `python3 scripts/onpage_check.py` output for each audited template (exit code 0 or every FAIL explained in the report).
2. URL Inspection results (Google-selected canonical, indexing state) for at least one URL per P1 indexing issue.
3. Rich Results Test pass for every template that keeps structured data.
4. Field CWV values (p75, mobile) copied from Search Console or PageSpeed Insights with the date.
5. A re-read of the fix list against the intake: scope covered, each fix has evidence, owner, effort and success metric, nothing recommends a deprecated rich result or robots.txt deindexing.

## Handover
- `seo-audit-<domain>-<yyyy-mm>.md` (or PDF) from `references/report-template.md`: summary, findings, roadmap.
- `fix-list.csv` with priorities.
- `evidence/` folder: exports, screenshots, saved HTML, checker output.
- A re-check date (usually 4–6 weeks after P1 fixes ship) and which Search Console "Validate fix" runs to start.

## Examples
1. "Do an SEO audit of https://www.example.com, here are my Search Console exports." → Standard audit, client-ready summary, P1–P3 fix list CSV, evidence folder.
2. "Half my product pages say 'Crawled - currently not indexed'. Why?" → Focused indexing audit: sample URL Inspections, duplication/quality analysis, template fixes, internal linking and sitemap changes, how to validate.
3. "We migrated to a new CMS last week and traffic dropped 40%." → Expert-level migration check: redirect map sample, canonical/robots/noindex regressions, sitemap, Search Status Dashboard comparison, day-by-day recovery plan.
4. "Quick SEO health check before we launch the German site." → Quick audit plus hreflang section: codes, return links, x-default, localized titles.

## References
- `references/audit-checklist.md`: the full checklist by area; read when running standard or higher.
- `references/cwv-and-structured-data.md`: CWV thresholds, causes and fixes; supported vs retired rich results; read for steps 6–7.
- `references/fix-prioritisation.md`: scoring and P1–P3 rules; read at step 10.
- `references/report-template.md`: client-ready report skeleton; read at step 11.
- `references/sources.md`: official sources with URLs; check before quoting any threshold or status.
- `scripts/onpage_check.py`: stdlib on-page checker for local HTML files; samples in `examples/`.
