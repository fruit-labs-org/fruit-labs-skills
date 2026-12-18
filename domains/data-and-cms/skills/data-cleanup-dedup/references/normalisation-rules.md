# Normalisation rules

Principle: keep the original column; write `<col>_clean` (display value) and `<col>_key` (aggressive match key). Display values stay human-readable; match keys can be ugly.

| Field | Display value (`_clean`) | Match key (`_key`) | Watch out |
|---|---|---|---|
| Any text | trim, collapse internal whitespace, Unicode NFC | NFKD, strip accents, casefold, remove punctuation | Non-breaking spaces (U+00A0) and zero-width chars survive naive trim |
| Person name | Title-case only if source is ALL CAPS; keep particles (van, de, O') | tokens sorted, casefold | Don't "fix" names you don't know the rules for |
| Company name | as entered, trimmed | drop legal suffixes (ltd, limited, inc, llc, plc, gmbh, pvt, sdn bhd…), `&`→`and`, drop "the" | Suffix list per country; don't drop from display |
| Email | trim, lowercase | same | Don't strip dots or `+tags` generally: that is provider-specific |
| Phone | E.164 (`+` country code + number) when country known | digits only, last 9–10 digits | Extensions, multiple numbers in one cell, missing country |
| Postcode | country format (uppercase, standard spacing) | no spaces, uppercase | Leading zeros lost in Excel |
| Address | expand or abbreviate consistently (Street/St, Road/Rd) | abbreviation table applied + casefold | Use a postal validation service for high-stakes data |
| Website | lowercase host, no trailing slash | host without `www.` | Shared hosting/platform domains are not identity |
| Dates | ISO 8601 `YYYY-MM-DD` | same | Ask the source's day/month order; a column whose max day ≤ 12 can't tell you |
| Money | Decimal, currency in its own column | — | Thousands separators and comma decimals by locale |
| Booleans | `true`/`false` | — | `Y`, `yes`, `1`, `x`, `✓` all appear |
| Junk | flag rows with `test`, `n/a`, `none`, `asdf`, `.` | — | Report, don't silently drop |

Regex starters (Python):
- Collapse whitespace incl. NBSP: `re.sub(r"[\s\u00a0\u200b]+", " ", s).strip()`
- Digits only: `re.sub(r"\D", "", s)`
- Mojibake check: `re.search(r"Ã.|â€", s)` → re-decode the source as UTF-8, don't patch characters by hand.

Order of operations: encoding fix → Unicode normalise → whitespace → field-specific → match key. Run the profiler after each stage if the data is unfamiliar.
