---
name: data-cleanup-dedup
description: Cleans and de-duplicates business data such as customer, contact, supplier and product lists, with profiling, normalisation rules, exact and fuzzy matching with blocking, a human review queue, written survivorship rules, and an audit log so every merge can be traced and undone. Use when the user says "clean up this spreadsheet", "remove duplicates", "dedupe our CRM", "merge duplicate contacts", "standardise addresses/phone numbers", "fuzzy match", "data quality" or "same customer appears three times".
license: MIT
metadata:
  author: Fruit Labs
  domain: data-and-cms
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Data cleanup and de-duplication

You get a cleaned dataset where every change is explainable: a profile of the mess, a written set of normalisation rules, duplicate candidates scored and reviewed, merges done by agreed survivorship rules, and an audit log (old values, new values, rule, reviewer) that lets anyone undo a merge. The bar: no record deleted without a trace, false merges kept near zero by human review of the grey zone, and the original file left untouched.

## Intake
1. **What is a duplicate here?** Same person, same company, same household, same product? Default: same real-world entity at the level the business bills or ships to.
2. **Which fields identify an entity?** Default: name + one strong identifier (email/tax ID/SKU/website domain) + address/postcode.
3. **Merge, flag or delete?** Default: merge into a surviving "golden" record, keep the losers as `merged_into=<id>` (soft), never hard-delete.
4. **Survivorship rules?** Default: most recent non-blank value for contact fields, source-of-truth system wins for legal/financial fields, union for tags/lists.
5. **Who reviews borderline matches?** Default: a named business owner reviews every pair between the review and auto-merge thresholds.
6. **Tool constraints?** Default: scripts on exported CSV; if the CRM has native merge (which preserves activity history), use it with the reviewed pair list.

## Output levels
- **quick**: profile + exact-duplicate list (after normalisation) + cleaned copy.
- **standard** (default): profile, normalisation rules, fuzzy candidate pairs with scores, review sheet, merged output, audit log.
- **detailed**: standard + threshold tuning on a labelled sample (precision/recall), survivorship doc per field, prevention rules at the point of entry.
- **expert**: detailed + repeatable pipeline (scheduled), match keys stored, CRM-native merge via API with history preserved, data-quality KPIs over time.
- **Audience switch**: `beginner` explains what fuzzy matching is and why review matters; `pro` gets rules, thresholds and commands; `client-ready` gets a before/after summary with counts and the decisions they need to make.

## Workflow
1. **Copy, never edit the original.** Work on `work/input.csv`; keep `raw/` read-only.
2. **Profile**: `python3 ../data-migration/scripts/csv_profile.py work/input.csv --key id`. Note blank rates, mixed types, encodings, obvious junk (`test`, `n/a`, `asdf`).
3. **Normalise** into new columns (keep originals): trim/collapse spaces, case, Unicode (NFKC; strip accents only for matching keys), phone to E.164 where country is known, emails lowercased and trimmed, postcode format per country, company legal suffixes removed for the match key only, dates to ISO 8601. Rules in `references/normalisation-rules.md`.
4. **Exact pass** on strong keys (normalised email, tax ID, SKU, website domain): group and send to review/auto-merge.
5. **Fuzzy pass** with blocking:
   ```
   python3 scripts/fuzzy_dedup.py work/input.csv --id id \
     --field name:text:3 --field street:text:1 --field postcode:exact:1 \
     --field phone:digits:2 --field website:url:2 \
     --block postcode:0 --block name:4 --threshold 0.80 --out work/pairs.csv
   ```
   Output: clusters on stdout, scored pairs in `pairs.csv` with a blank `decision` column. The script never modifies input and refuses to overwrite.
6. **Set thresholds from a labelled sample**: label ~100 pairs across the score range; pick `auto ≥ T_high` (no false merges in sample) and `review between T_low and T_high`. See `references/matching-and-survivorship.md`.
7. **Review** the grey zone: reviewer fills `decision` = `merge` / `not-dup` / `review`. Store "not-dup" pairs so they aren't proposed again.
8. **Merge** by survivorship rules into `out/clean.csv`; write `out/merge_log.csv` (`merge_id, survivor_id, merged_id, field, old_value, new_value, rule, decided_by, decided_at`).
9. **Reconcile**: input rows = output rows + merged-away rows; every merged ID appears in the log once.
10. **Prevent recurrence**: validation at entry (required formats, duplicate check on create), owner for the list.

## Quality bar
- [ ] Original data preserved unchanged; outputs are new files.
- [ ] Normalisation rules written and applied by script (re-run gives same result).
- [ ] Phone numbers stored in E.164 format (ITU-T E.164) where the country is known.
- [ ] Dates in ISO 8601; text UTF-8, Unicode-normalised (NFC/NFKC) consistently.
- [ ] Thresholds chosen from a labelled sample; precision on auto-merges = 100 % on the sample.
- [ ] Every merge in the audit log with rule and decider; reversible.
- [ ] Row reconciliation: input = clean + merged-away (+ rejected junk, listed).
- [ ] Personal data: only fields needed for matching used; working copies deleted after sign-off (GDPR Art. 5 accuracy and minimisation principles).

## Common mistakes
- **Over-merging common names.** Two different people called the same thing at the same company. Fix: require a second strong field; never auto-merge on name alone.
- **Matching on raw values.** `Ltd` vs `Limited`, `St` vs `Street`, `+00 555…` vs `555…` miss. Fix: normalised match keys.
- **Comparing every row to every row.** n² blows up (100k rows = ~5 billion pairs). Fix: blocking keys (postcode, first letters, email domain), several blocks to cover typos.
- **Choosing a threshold by gut.** Fix: labelled sample, measure.
- **Losing history.** Deleting duplicates in the CRM drops activities, orders, consents. Fix: use the CRM's native merge, which re-parents history; export first.
- **Survivor = first row.** Old, incomplete data wins. Fix: field-level survivorship rules.
- **Consent/opt-out lost in merge.** Fix: most restrictive consent wins (an opt-out on any record survives).
- **Excel cleanup.** Leading zeros, long numbers and dates corrupted. Fix: scripts or Power Query with text types.

## Verify before done
1. Show the profile before and after (blank rates, distinct counts, duplicate key count = 0 on the strong key).
2. Show the labelled-sample result: false merges at the chosen auto threshold (must be 0).
3. Show the reconciliation numbers and that `merge_log.csv` covers every merged ID.
4. Spot-check 10 merged clusters by eye.

## Handover
- `out/clean.csv`, `out/merge_log.csv`, `work/pairs.csv` with decisions, `not_dup_pairs.csv`.
- `rules.md`: normalisation, match keys, thresholds, survivorship per field.
- How to re-run (commands), and the prevention checklist for the source system.

## Examples
1. "Our contact list has 12,000 rows and lots of duplicates; clean it." → profile, normalised keys, exact + fuzzy pass, review sheet of the grey zone, merged list with audit log.
2. "Standardise these supplier names and addresses before we import them into the new ERP." → normalisation rules, cleaned columns alongside originals, junk report.
3. "Find duplicate products across two catalogues where SKUs differ." → fuzzy match on title + brand + key attributes, blocking by category, reviewed crosswalk.
4. "Undo the merge of these two customers." → reverse from merge log, restore the merged record's values.

## References
- `references/normalisation-rules.md`: per-field cleaning rules and regex patterns. Read at step 3.
- `references/matching-and-survivorship.md`: scoring, blocking, threshold tuning, survivorship patterns, audit log format. Read at steps 5–8.
- `references/sources.md`: standards and docs.
- `scripts/fuzzy_dedup.py` (stdlib Python, read-only, refuses overwrite); sample in `examples/accounts_sample.csv`.
