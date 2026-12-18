---
name: data-migration
description: Plans and runs a data migration from spreadsheets, an old website or a legacy database into a new CMS or database, with a field mapping document, profiling, dry run, reconciliation (row counts, control totals, checksums, referential checks), cutover runbook, rollback plan and 301 redirect map for site moves. Use when the user says "migrate our data", "move from Excel to a database", "import the old site into WordPress/Shopify/Webflow", "replatform", "switch CMS", "data mapping", "cutover plan", "redirect map" or "nothing must get lost in the move".
license: MIT
metadata:
  author: Fruit Labs
  domain: data-and-cms
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Data migration (spreadsheet / old site → new CMS or database)

You get a migration that can be proven complete: a signed-off field mapping, a profiled source, a rehearsed dry run whose numbers reconcile with the source, a timed cutover runbook with a go/no-go gate, a tested rollback, and (for websites) a redirect map with no chains, loops or dumps to the home page. The bar: every source record is either in the target, or on an exceptions list someone signed off. "It looks fine" is not evidence.

## Intake
Ask only what changes the plan. Defaults let you proceed when the user says "you decide".
1. **Source and target?** (files, export format, platform, API access). Default: ask for a full export as CSV (UTF-8) plus read-only API/DB access.
2. **What must move, and what may be left behind?** (entities, history depth, drafts, media, users). Default: all live records + media; archive the rest as a frozen export.
3. **Is this a website (URLs change)?** Default: yes if the source has public pages → redirect map is mandatory.
4. **Cutover style?** Big-bang with content freeze vs phased/delta sync. Default: big-bang with a short freeze for < ~50k records; delta sync if the business can't freeze.
5. **Downtime / freeze window allowed?** Default: one low-traffic window, content freeze from final export to go-live.
6. **Who signs off the mapping and the go/no-go?** Default: one business owner per entity; the agent never self-approves.

## Output levels
- **quick**: mapping table + one-page checklist (export → transform → load → count check → redirects).
- **standard** (default): mapping doc, profiling report, scripted transform, dry run with reconciliation report, cutover runbook, rollback plan, redirect map linted.
- **detailed**: standard + two rehearsals timed, exceptions register, delta-sync plan, post-go-live monitoring for 30 days (404s, search coverage, record drift).
- **expert**: detailed + idempotent re-runnable loader keyed on source IDs, ID crosswalk table kept permanently, automated reconciliation in CI, data-retention/PII review.
- **Audience switch**: `beginner` explains each step and why; `pro` gives the runbook and scripts only; `client-ready` adds a plain-language summary of risk, freeze window and sign-off points.

## Workflow
1. **Inventory.** List every entity (products, posts, customers, orders, media, users), its count, its owner, and every URL (from sitemap, CMS export, analytics top pages, server logs). Save `inventory.md`.
2. **Profile the source.** Run for each export:
   `python3 scripts/csv_profile.py export/products.csv --key sku > profile/products.txt`
   Exit code 2 = duplicate or blank keys. Read blank rates, ambiguous dates (`03/04/2025`), numbers with commas, ragged rows. Every finding becomes a mapping rule or a cleanup task (hand dedup to `data-cleanup-dedup`).
3. **Write the mapping doc** from `references/mapping-template.md`: one row per target field with source field, transform rule, default, required?, validation, example in/out. Include an ID crosswalk (old ID → new ID) and a lookup table for every enum/category. Get it signed.
4. **Build the transform as a script**, never hand-edits in Excel: deterministic, re-runnable, writes `out/` files plus `exceptions.csv` for rows it refuses. Keep source IDs in the target (custom field/metafield/column `legacy_id`).
5. **Load in order of dependency**: reference data (categories, authors, tags) → parents → children → media → relationships. Use the platform's bulk path (see `cms-setup-content-upload`).
6. **Dry run into staging**, then export the target and reconcile:
   `python3 scripts/reconcile_csv.py export/products.csv staging_export/products.csv --key sku --map name=title --sum price`
   Checks: row counts, missing/unexpected keys, duplicates, per-column mismatches, control totals. Add referential checks (orphans) per `references/validation-checklist.md`. Iterate until RESULT: RECONCILED or every gap is in the signed exceptions register.
7. **Redirect map (sites).** Build `redirects.csv` (`old,new`) from the URL inventory; one-to-one where content exists, nearest relevant parent where it doesn't, 410 for intentionally removed. Lint:
   `python3 scripts/check_redirects.py redirects.csv --live new_urls.txt`
   No chains, loops, self-redirects or conflicting duplicates. Use server-side 301/308 and keep them at least a year.
8. **Rehearse cutover** end to end with timings; write `cutover-runbook.md` and `rollback.md` from `references/cutover-rollback-runbook.md`. Rollback must be tested once, not just written.
9. **Cutover**: freeze → final export → checksums → load → reconcile → smoke test → go/no-go → switch DNS/redirects → unfreeze. Log each step with time and result.
10. **Post-go-live**: watch 404s and redirect hits daily for 2 weeks, search console coverage, record drift; keep the frozen source export read-only until sign-off plus the agreed retention period.

## Quality bar
- [ ] Every target field has a mapping row with source, rule and owner sign-off.
- [ ] Source profiled: blank/duplicate keys, encodings (UTF-8), date and number formats resolved in rules.
- [ ] Transform is a script under version control; re-running it gives identical output (fingerprint from `csv_profile.py` matches).
- [ ] Reconciliation passes: row counts equal (or difference = signed exceptions), zero missing keys, control totals equal, zero orphans.
- [ ] Spot check ≥ 20 random records field-by-field plus the 10 largest/oldest/most complex.
- [ ] Legacy ID stored on every migrated record; ID crosswalk saved.
- [ ] Media: count matches, no hotlinks to the old host remain (search content for old domain).
- [ ] Redirects: server-side 301/308, direct to final URL, no chains/loops, no mass redirect to home page, kept ≥ 1 year (Google Search Central site-move guidance).
- [ ] New sitemap submitted; Change of Address used only for domain changes.
- [ ] Backups of source and target taken and restore-tested before cutover.
- [ ] Rollback rehearsed with a measured time, within the agreed window.
- [ ] Personal data moved only where needed; access to exports restricted and temp copies deleted after sign-off (data-minimisation principle, e.g. GDPR Art. 5).

## Common mistakes
- **Mapping in someone's head.** Fields silently dropped (meta descriptions, alt text, SEO titles, custom fields). Fix: mapping doc lists every source column, including "not migrated, because…".
- **Excel opened the CSV.** Leading zeros lost (SKUs, postcodes), long IDs turned to `1.23E+15`, dates flipped DD/MM↔MM/DD, UTF-8 mangled. Fix: never round-trip through Excel; import as text via Power Query or work in scripts.
- **Counting rows, not checking content.** Counts match but prices were truncated or HTML escaped. Fix: control totals + column comparison + random spot checks.
- **Loading children before parents.** References resolve to nothing or to the wrong item. Fix: dependency order and a crosswalk.
- **No delta plan.** Orders/posts created during the gap are lost. Fix: content freeze, or delta export by `updated_at` since the final export.
- **Redirect chains from earlier migrations.** Old→older→new adds hops. Fix: flatten with `check_redirects.py` (it reports chains), include the previous site's redirect map.
- **Everything redirected to the home page.** Treated as soft 404s and loses relevance. Fix: nearest relevant page, or 410.
- **Rollback that's never been run.** Fix: rehearse it; time it; decide the go/no-go deadline beforehand.
- **Platform overwrite rules.** e.g. a Shopify CSV that omits option columns deletes existing variants. Fix: read the import rules (see `cms-setup-content-upload`), test on 5 records first.

## Verify before done
Show, don't claim:
1. Profiling output for each source file, with the issues list resolved or logged.
2. `reconcile_csv.py` output ending `RESULT: RECONCILED` (or the failures matched one-to-one to the signed exceptions register).
3. Orphan/referential query results = 0 (SQL or exported-ID check).
4. `check_redirects.py` output ending `RESULT: clean`, plus a sample of 20 old URLs fetched returning 301 → 200 at the final URL (e.g. `curl -sI <old-url>`).
5. Rollback rehearsal log with duration.

## Handover
- `inventory.md`, `mapping.md` (signed), `profile/`, transform script + README to re-run it.
- `reconciliation-report.md` with the script outputs, `exceptions.csv` with sign-off.
- `cutover-runbook.md`, `rollback.md`, timed rehearsal log.
- `redirects.csv` + lint output + server/platform config snippet.
- ID crosswalk, frozen source export location, and the date it may be deleted.

## Examples
1. "We have 4,000 products in an Excel file and want them in Shopify." → profiling report, mapping to Shopify CSV columns, 5-row test import, full dry run, reconciliation, go-live checklist.
2. "Move our old WordPress blog into Webflow without losing SEO." → URL inventory, mapping to CMS collection fields, CSV/API load plan within Webflow limits, linted 301 map, post-launch 404 watch.
3. "Our customer list lives in three spreadsheets; migrate it into Postgres." → dedup hand-off, schema with constraints, idempotent loader keyed on legacy IDs, reconciliation with control totals and orphan checks.
4. "Write a cutover and rollback plan for Saturday's switch." → timed runbook with go/no-go gate, freeze window, rollback trigger and steps.

## References
- `references/mapping-template.md`: the field mapping doc and crosswalk template. Read at step 3.
- `references/validation-checklist.md`: reconciliation checks, SQL for orphans/totals, spot-check method. Read at step 6.
- `references/cutover-rollback-runbook.md`: runbook and rollback templates, go/no-go criteria. Read at step 8.
- `references/sources.md`: official docs behind the rules above.
- Scripts: `scripts/csv_profile.py`, `scripts/reconcile_csv.py`, `scripts/check_redirects.py` (stdlib Python, read-only; samples in `examples/`).
