# Data and CMS cheat sheet

## Golden rules
- Never edit the original. Copy to `work/`, write new files, keep `raw/` read-only.
- Definitions before data: mapping doc, KPI dictionary, normalisation rules, all signed off.
- Prove it with numbers: row counts, missing keys, control totals, orphans, spot checks.
- Test with 5 records before 5,000. Dry run before cutover. Restore before you need to.
- Never round-trip CSVs through Excel (leading zeros, long IDs, dates, UTF-8 break).
- Secrets in env vars only (`DATABASE_URL`, `SHOPIFY_ADMIN_TOKEN`, `WEBFLOW_API_TOKEN`, `WP_APP_PASSWORD`).

## Migration
- Profile: `python3 csv_profile.py export.csv --key id` (exit 2 = duplicate/blank keys).
- Reconcile: `python3 reconcile_csv.py src.csv tgt.csv --key id --map name=title --sum price`.
- Redirects: `python3 check_redirects.py redirects.csv --live new_urls.txt` (chains, loops, dumps).
- Load order: reference data → parents → children → media → relationships.
- Store `legacy_id` on every record; keep the ID crosswalk forever.
- Redirects: server-side 301/308, straight to final URL, keep ≥ 1 year, no mass redirect to home.
- Go/no-go criteria and rollback trigger decided before the day; rollback rehearsed and timed.

## CMS uploads
- Shopify CSV: UTF-8 + LF; Title required; URL handle for variants/updates; ≤ 3 options; ≤ 250 images.
- Shopify: omitted option columns delete variants; blank cell overwrites, omitted column keeps.
- Shopify API: GraphQL (`productSet`, bulk JSONL ≤ 100 MB); REST is legacy.
- Webflow CSV ≤ 4 MB; numbers plain; images direct URLs; references by slug; File fields manual.
- Webflow API: 60/120 req/min by plan; ≤ 100 items per bulk create; items default to draft.
- Webflow Premium plan (2026): 20,000 items, 40 collections. Check the site's plan.
- WordPress: WP-CLI on server (`wp post create --porcelain`, `wp media import --featured_image`).
- WP REST: application passwords over HTTPS; `per_page` ≤ 100; `X-WP-TotalPages`.
- `wp search-replace old new --dry-run` first; it handles serialized data.

## Cleanup and dedup
- Keep originals; add `_clean` and `_key` columns.
- Phones E.164, dates ISO 8601, Unicode normalised, emails trimmed + lowercased.
- Block before comparing; never auto-merge on name alone.
- Thresholds from a labelled sample: auto ≥ T_high (0 false merges), review between, ignore below.
- Survivorship per field; opt-outs always survive; log every merge (old → new, rule, who).

## Dashboards
- KPI = formula + grain + filters + time zone + source of truth + owner + target.
- Ratios from summed numerator/denominator, never averaged averages.
- Trend → line; compare → sorted bar; parts ≤ 3; exact values → table; no gauges/3D.
- Default to last complete period; show "last refreshed".
- Looker Studio Sheets freshness default 15 min; owner's credentials expose owner's data to viewers.
- Power BI RLS applies to Viewers only; test with a real viewer account.
- Metabase: most permissive group wins; lock down "All users".
- WCAG 2.2: don't rely on colour; text 4.5:1; chart marks 3:1.

## Sheets / Excel
- Formula → QUERY/Power Query → script, in that order.
- XLOOKUP (exact by default) over VLOOKUP; FILTER with `if_empty` in Excel; LET for readability.
- XLOOKUP not in Excel 2016/2019; LAMBDA needs Microsoft 365 or Excel 2024.
- Apps Script: 6 min/run, custom functions 30 s, 20 triggers/user/script, trigger runtime 90 min (consumer) / 6 h (Workspace) per day.
- One `getValues()`, one `setValues()`; `LockService` around shared writes; release in `finally`.
- Simple `onEdit`: 30 s, no authorised services, not fired by script edits.
- Office Scripts via Power Automate: 5 MB payloads, 120 s, 1,600 runs/user/day, no `fetch`.

## SQL (PostgreSQL)
- Identity PKs; UNIQUE on natural keys; FKs everywhere and index every FK column.
- `numeric` + currency code for money; `timestamptz` for moments; `text` + CHECK for strings.
- Half-open ranges (`>= a AND < b`); `NOT EXISTS` not `NOT IN`.
- Constraints are business rules: NOT NULL, CHECK, UNIQUE, EXCLUDE for overlaps.
- Versioned migrations only; expand → backfill → contract; `CREATE INDEX CONCURRENTLY`.
- `pg_dump -Fc` + `pg_dumpall --globals-only` + PITR; restore-test on a schedule.
