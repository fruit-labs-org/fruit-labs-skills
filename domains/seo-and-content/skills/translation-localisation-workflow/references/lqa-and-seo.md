# LQA and multilingual SEO

## LQA (linguistic quality assurance) scorecard
Sample: ~1,000–2,000 words per locale per release or all strings of a critical flow (signup, checkout). Review in context (staging build), not only in a spreadsheet.

Error typology (MQM-style, simplified):
| Dimension | Examples |
|---|---|
| Terminology | Not the glossary term; inconsistent term |
| Accuracy | Mistranslation, omission, addition, untranslated text, wrong number |
| Fluency / linguistic | Grammar, spelling, punctuation, unnatural phrasing |
| Style | Wrong formality, off-tone, ignores style guide |
| Locale conventions | Date/number/currency format, quotes, units |
| Design / markup | Truncation, overlap, broken placeholder or tag, wrong direction |
| Verity / compliance | Wrong for the market (legal, cultural), offensive content |

Severity weights (agree up front; common practice): neutral 0 · minor 1 · major 5 · critical 25 (critical = misleads, legal/safety risk, blocks a task).
Penalty per 1,000 words = weighted points ÷ words reviewed × 1,000 (or your TMS's formula). Agree the pass threshold before review (stricter for UI and checkout than for help articles); any critical error = fail regardless of score. Record each error: id, key/segment, dimension, severity, source, target, fix, translator response.

## Multilingual SEO checklist
- [ ] URL structure decided: subfolders (`/de/`, simplest, shares domain signals), subdomains, or ccTLDs (strong geo signal, more overhead). Avoid URL parameters (`?lang=de`) for indexable locales (Google advises against them).
- [ ] One locale per URL; no mixing languages in main content.
- [ ] hreflang (HTML `<link>`, HTTP header or sitemap — pick one): ISO 639-1 language + optional ISO 3166-1 alpha-2 region; self-reference; reciprocal; fully qualified URLs; `x-default` for selector/global page.
- [ ] Use region codes only when content differs by region (`es-ES` vs `es-MX`); otherwise language-only (`es`).
- [ ] Each locale page self-canonicalises (don't canonicalise translations to the English page).
- [ ] Localized title, meta description, H1, slug, alt text, structured data text fields, Open Graph tags.
- [ ] Keyword research per market (search volume tools for that country; Search Console country filter once live). Translate meaning, then pick the terms people there actually search.
- [ ] Internal links stay within the locale; language switcher links to the equivalent page (not the locale home).
- [ ] No forced redirects by IP/`Accept-Language`; suggest via banner; let users and crawlers reach every locale.
- [ ] Per-locale XML sitemaps; submitted in Search Console; monitor Page indexing per locale folder.
- [ ] Untranslated or low-value MT pages: don't publish as indexable until post-edited (scaled content abuse risk).
- [ ] Search Console: add the locale subfolder as a separate URL-prefix property if you need per-market reporting views.

## hreflang example (HTML, on every version)
```html
<link rel="alternate" hreflang="en" href="https://www.example.com/pricing/">
<link rel="alternate" hreflang="de" href="https://www.example.com/de/preise/">
<link rel="alternate" hreflang="es-MX" href="https://www.example.com/es-mx/precios/">
<link rel="alternate" hreflang="x-default" href="https://www.example.com/pricing/">
```
Validate with `onpage_check.py` (web-seo-audit) on each version's saved HTML and confirm every target lists all the others.
