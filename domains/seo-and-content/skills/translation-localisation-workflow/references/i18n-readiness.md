# i18n readiness checklist

## Strings
- [ ] All user-facing text in resource files (JSON/XLIFF/PO/etc.), including errors, emails, notifications, alt text, PDFs.
- [ ] Whole sentences per key; no concatenation of fragments. Word order changes across languages.
- [ ] Named placeholders (`{name}`), not positional `%s` chains; translators can reorder named ones.
- [ ] Plurals and selects via ICU MessageFormat: `{count, plural, one {# item} other {# items}}`. CLDR defines categories zero/one/two/few/many/other per language; code must not assume one/other.
- [ ] Context for each key: description, screenshot, max length, where it appears.
- [ ] Same English word in different contexts = different keys ("Save" button vs "Save 20%" badge).
- [ ] No text inside images/SVG paths; if unavoidable, keep layered sources for each locale.

## Locale data (use CLDR-backed libraries; never hand-roll formats)
- Dates/times: `Intl.DateTimeFormat`, ICU, or platform equivalents; store UTC, display in the user's time zone.
- Numbers and currency: `Intl.NumberFormat` (decimal/grouping separators differ: 1,234.5 vs 1.234,5 vs 1 234,5).
- Sorting: locale-aware collation (`Intl.Collator`).
- Names and addresses: don't force first/last name or a US address shape.
- Units, paper sizes, phone formats, first day of week: from locale data.
- Locale identifiers: BCP 47 tags (`pt-BR`, `zh-Hant-TW`); hreflang uses ISO 639-1 + ISO 3166-1 alpha-2 (+ optional script).

## Encoding and fonts
- [ ] UTF-8 everywhere: database, APIs, files, email.
- [ ] Fonts cover target scripts (CJK, Arabic, Devanagari, Thai); fallback stacks defined; check font file size impact.
- [ ] Line-breaking and hyphenation: CJK and Thai don't use spaces between words; don't break on spaces only.

## Layout and expansion (W3C "Text size in translation", IBM figures)
| English source length (chars) | Typical expansion |
|---|---|
| up to 10 | 200–300% |
| 11–20 | 180–200% |
| 21–30 | 160–180% |
| 31–50 | 140–160% |
| 51–70 | 151–170% |
| over 70 | 130% |
- Flexible containers; no fixed-width buttons or tabs; allow wrapping; test the longest locale (often German/Finnish for length, CJK for line height).
- Translations can also be shorter: watch for awkward white space.
- Database field lengths sized for expansion.

## Right-to-left (Arabic, Hebrew, Persian, Urdu)
- [ ] `<html dir="rtl" lang="ar">`; use the `dir` attribute in markup, not only CSS `direction`.
- [ ] CSS logical properties (`margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`).
- [ ] Mirror directional icons (back/forward arrows, progress); don't mirror logos, media play buttons, clocks, checkmarks.
- [ ] Bidi isolation for user-generated or LTR fragments inside RTL text (`<bdi>`, `dir="auto"`, Unicode isolates).
- [ ] Numbers: check whether the locale uses Western or Arabic-Indic digits (CLDR numbering systems) and keep phone numbers/codes LTR.

## Pseudo-localisation
Generate a pseudo locale that: wraps strings in markers (`[!! … !!]`) to spot truncation and concatenation; adds accents (`Ŝàvé`) to test encoding and fonts; expands by 30–40% (more for short strings); optionally a pseudo-RTL locale. Walk every key screen and log every hard-coded string and clipped label.

## Accessibility
- [ ] `lang` on `<html>` per locale (WCAG 3.1.1); inline language changes marked (3.1.2) so screen readers switch voices.
- [ ] Alt text and ARIA labels translated (they live in the string files, not in templates).
