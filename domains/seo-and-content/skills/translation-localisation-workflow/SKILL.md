---
name: translation-localisation-workflow
description: Plans and runs translation and localisation of a website, app or content: i18n readiness review, glossary/termbase and style guide, translation memory, machine translation with human post-editing (ISO 18587), human translation with revision (ISO 17100), locale formats from Unicode CLDR, plurals, right-to-left layouts, string expansion, linguistic QA (LQA) and multilingual SEO with hreflang and localized metadata. Use when the user asks to "translate my website", "localise the app", "add German/Arabic", "set up a translation workflow", "machine translation vs human", "glossary for translators", "hreflang for languages", "multilingual SEO", or "check our translations".
license: MIT
metadata:
  author: Fruit Labs
  domain: seo-and-content
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Translation and localisation workflow

Delivers a localisation plan and the assets to run it: i18n readiness findings, a glossary/termbase, a style guide per locale, a translation path per content type (MT + post-editing or human translation + revision), an automated QA pass on string files, a scored linguistic QA sample, and localized pages that search engines can find (hreflang, localized titles and URLs). The process follows the structure of ISO 17100 (translation, check, revision by a second linguist) and ISO 18587 (full post-editing of machine translation), CLDR locale data and W3C internationalization guidance. Users are told to buy or consult the ISO standards for certification-level compliance; this skill follows their structure, not their full text.

## Intake
1. **What is being localised**: website pages, app UI strings, legal pages, marketing, help centre, product data? Default: **UI strings + key website pages; legal pages only by a qualified legal translator**.
2. **Target locales**: language + region (e.g. `de-DE`, `fr-CA`, `ar-SA`). Default: **language-only where one version serves all regions; add region only when content differs (prices, law, spelling)**.
3. **Risk and visibility per content type**: Default: **high (legal, safety, medical, checkout, marketing hero) = human translation + revision; medium (help docs, blog) = MT + full post-editing; low (internal, user-generated, long tail) = MT with light checks and a label**.
4. **Tech stack and file formats**: JSON, XLIFF, PO, YAML, CMS fields? Default: **inspect the repo/CMS; prefer a translation management system (TMS) that keeps TM and glossary**.
5. **Existing assets**: glossary, previous translations, style guide, brand terms that must not be translated. Default: **build a 50–150 term glossary from the source before any translation starts**.
6. **SEO for new locales**: should localized pages rank? Default: **yes for marketing pages: separate URLs per locale (subfolders), hreflang, localized metadata and keyword research per market**.
7. **Who reviews**: in-market reviewer available? Default: **require one native in-market reviewer per locale for high-visibility content**.

## Output levels
- **quick**: i18n readiness checklist results + recommended workflow per content type + glossary seed.
- **standard** (default): quick + glossary/termbase, style guide per locale, TM/MT setup, `locale_qa.py` pass, LQA sample on 1–2 key pages, hreflang plan.
- **detailed**: standard + full LQA scorecard (MQM-style), RTL/expansion layout test plan, localized SEO keyword map, release checklist and update workflow (continuous localisation).
- **expert**: detailed + vendor/linguist qualification criteria aligned to ISO 17100, MT engine evaluation on your content, cost-per-quality model without prices, governance (term change requests, query log), and multi-market legal/content variants.
- Audience: **beginner** explains TM, termbase, MTPE, LQA in one line each; **pro** gets checklists and configs; **client-ready** gets a plan doc with decisions, risks and owners.

## Workflow
1. **i18n readiness** (`references/i18n-readiness.md`): externalised strings (no hard-coded text), ICU/CLDR plurals and gender, no string concatenation, placeholders named, Unicode (UTF-8) end to end, locale-aware dates/numbers/currency via CLDR-backed libraries (e.g. `Intl` in JavaScript), layouts that tolerate expansion and RTL (`dir`, CSS logical properties), `lang` attribute per page, images without baked-in text, pseudo-localisation run.
2. **Pseudo-localise** before real translation: expand strings ~30–40% (more for short strings), add accented and RTL markers, then walk the UI. Fix truncation and hard-coded text now; it's 10× cheaper than after translation.
3. **Glossary/termbase** (`references/glossary-and-tm.md`): source term, definition, part of speech, context, do-not-translate flag, approved target per locale, forbidden variants, notes. Get in-market reviewer approval before volume work.
4. **Style guide per locale**: formality (du/Sie, tu/vous), tone, punctuation and spacing rules (e.g. French non-breaking space before `:;!?`), units, date and number formats, brand names, gender-inclusive language policy.
5. **Choose the path per content type**:
   - Human translation → self-check by translator → revision by a second qualified linguist (ISO 17100 structure) → optional in-market review.
   - MT → full post-editing to human-quality (ISO 18587) → revision on high-risk content.
   - Light post-editing / raw MT only for low-risk content, clearly labelled to users.
   Always feed the glossary and TM to translators and MT (custom terminology/glossary features where available).
6. **Prepare files**: export strings with context (screenshots, character limits, comments for translators, max length); lock do-not-translate segments; never send code.
7. **Translate** in a TMS/CAT tool so TM grows and stays reusable; track queries in a shared query log; answer them in the source/glossary.
8. **Automated QA**: `python3 scripts/locale_qa.py en.json de.json fr.json --allow allow.txt` for missing/stale keys, placeholder and ICU argument mismatches, empty and untranslated strings, expansion beyond W3C bands. Plus the CAT tool's QA (numbers, tags, terminology, spacing).
9. **Linguistic QA (LQA)** (`references/lqa-and-seo.md`): in-context review on a staging build by an in-market reviewer; score a sample with an MQM-style error typology and severities; pass/fail threshold agreed up front.
10. **Multilingual SEO**: one URL per locale (subfolder `/de/` is simplest), hreflang with self-reference and return links, `x-default`, localized title/meta/H1/URL slug/alt text, keyword research per market (not just translated keywords), localized internal links, no automatic redirects based on IP or browser language that trap crawlers or users (offer a banner instead), per-locale sitemaps.
11. **Release and maintain**: continuous localisation (new strings flow to the TMS on each merge), a freeze before releases, TM and glossary updates after LQA, and a rule that untranslated strings fall back to the source language, never to keys.

## Quality bar
- [ ] No hard-coded user-facing strings; plurals via ICU/CLDR rules; no concatenated sentences (W3C i18n).
- [ ] Every target file passes `locale_qa.py` (no missing keys, placeholder mismatches or empty strings).
- [ ] Glossary approved by an in-market reviewer before volume translation; terminology errors are zero in LQA sample.
- [ ] High-risk content translated by a qualified translator and revised by a second linguist (ISO 17100 structure); MT content fully post-edited where published as human-quality (ISO 18587).
- [ ] Dates, numbers, currency, addresses and names formatted from CLDR data, not hand-written patterns.
- [ ] RTL locales: `dir="rtl"` on the root, CSS logical properties, mirrored icons where directional, bidi-safe placeholders; tested in-context.
- [ ] UI tested with pseudo-localisation and real target strings; no truncation or overlap at expansion levels per W3C guidance.
- [ ] `lang` attribute correct per page (WCAG 2.2 SC 3.1.1) and on inline foreign passages (SC 3.1.2).
- [ ] hreflang valid (ISO 639-1 + optional ISO 3166-1 alpha-2), self-referencing, reciprocal, fully qualified; localized metadata per page (Google localized versions guidance).
- [ ] LQA score meets the agreed threshold; legal pages reviewed by qualified legal translator/lawyer.

## Common mistakes
- **Translating before internationalising.** Hard-coded strings, concatenation ("You have " + n + " items") and fixed-width buttons surface after the translation budget is spent. Fix: readiness review + pseudo-localisation first.
- **No glossary.** Three translators produce three words for "workspace". Fix: termbase before volume, enforced in the CAT/MT tool.
- **Assuming English plural rules.** Arabic has six plural categories, Polish four forms in practice. Fix: ICU MessageFormat with CLDR plural categories.
- **Translating keywords literally.** People in the target market search differently. Fix: keyword research per market; localize, don't transcreate blindly.
- **Publishing raw MT at scale for SEO.** Low-value auto-generated pages risk Google's scaled content abuse policy and hurt trust. Fix: post-edit, or noindex low-value MT pages.
- **IP-based auto-redirects.** Googlebot (mostly US IPs) and travellers can't reach other locales. Fix: suggestion banner and a visible language switcher; `x-default`.
- **hreflang without return links or with `en-UK`.** Google ignores the set. Fix: validate codes, reciprocity, self-reference.
- **Flags for languages.** Flags are countries; Spanish isn't Spain. Fix: language names in their own language ("Deutsch", "Français").
- **Translators without context.** "Save" (file) vs "Save" (money). Fix: screenshots, comments, character limits, query log.

## Verify before done
1. Show `locale_qa.py` output for every target file (exit 0 or every remaining issue explained).
2. Show pseudo-localised and real-locale screenshots of key screens, including one RTL screen if applicable.
3. Show the LQA scorecard for the sample with pass/fail against the threshold.
4. Run `onpage_check.py` (from `web-seo-audit`) on a saved localized page: hreflang codes valid, canonical self-referencing, `lang` correct.
5. Confirm glossary approval, reviewer names/roles (no personal data in shared docs beyond roles), and legal-page review status.

## Handover
- `localisation-plan.md`: locales, workflow per content type, owners, risks.
- `glossary.csv` (termbase) and `style-guide-<locale>.md`.
- TM export (TMX) and MT glossary config, if used.
- QA outputs: `locale_qa` reports, LQA scorecard, screenshots.
- SEO: hreflang map, per-locale sitemaps, localized keyword map.
- Maintenance rules: continuous localisation flow, freeze dates, term change process.

## Examples
1. "We want our SaaS app in German, French and Arabic. Where do we start?" → Readiness review, pseudo-localisation plan, workflow per content type, RTL checklist, glossary seed, timeline.
2. "Check our de.json and fr.json against en.json before release." → `locale_qa.py` reports with fixes, plus a short in-context review checklist.
3. "Should we use machine translation for our help centre?" → Risk matrix: MT + full post-editing for articles, human for legal/safety, label for raw MT, cost drivers without prices, quality gates.
4. "Set up multilingual SEO for our new Spanish pages." → URL structure, hreflang map with `es` vs `es-MX` decision, localized metadata, keyword research per market, verification steps.

## References
- `references/i18n-readiness.md`: engineering checklist, CLDR/ICU, RTL, expansion; read at steps 1–2.
- `references/glossary-and-tm.md`: termbase template, style guide template, TM/MT setup, ISO 17100/18587 process structure; read at steps 3–7.
- `references/lqa-and-seo.md`: LQA scorecard, error typology, multilingual SEO checklist; read at steps 9–10.
- `references/sources.md`: official sources.
- `scripts/locale_qa.py`: JSON locale file QA; samples in `examples/`.
