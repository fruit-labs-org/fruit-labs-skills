# Matching, thresholds and survivorship

## Matching ladder (cheap and certain first)
1. **Exact on strong key** (normalised email, tax/VAT ID, SKU, domain): candidates for auto-merge, still check for shared/role addresses (`info@`, `sales@`) that many entities use.
2. **Exact on composite key** (name_key + postcode): high confidence.
3. **Fuzzy** on weighted fields (`fuzzy_dedup.py`): text similarity = max(edit-based ratio, token-sorted ratio) so "Supplies Northwind" ≈ "Northwind Supplies".
4. **Never** auto-merge on one fuzzy field.

## Blocking
- Compare only records sharing a block key. Use 2–3 blocks so one typo doesn't hide a pair: e.g. postcode, first 4 chars of name key, phone last 6 digits.
- Block size explodes on common values (blank postcode, "info"). The script skips blocks > 2000 records and warns; tighten the key.
- Pair count per block = n(n−1)/2: a block of 2,000 = ~2 million comparisons.

## Weights (starting point, tune on your data)
| Field | Weight | Why |
|---|---|---|
| Strong ID (email/tax ID/domain) | 2–3 | near-unique |
| Name | 3 | always present, noisy |
| Phone digits | 2 | strong when present, often blank |
| Postcode | 1 | shared by neighbours |
| Street | 1 | abbreviations vary |
Blank-on-either-side fields are skipped, not scored 0; `--min-fields` (default 2) stops one-field matches.

## Choosing thresholds
1. Run at a low threshold (e.g. 0.70) to get a wide candidate set.
2. Label a stratified sample: ~20 pairs in each score band (0.70–0.80, 0.80–0.90, 0.90–0.95, 0.95–1.00).
3. `T_high` = lowest score above which every labelled pair is a true duplicate → auto-merge.
4. `T_low` = score below which no labelled pair is a duplicate → ignore.
5. Between them → human review. If the review band is too big to staff, add a field, improve normalisation, or accept more review, not a lower `T_high`.
Record precision (true merges / proposed merges) and the review-band size in `rules.md`.

## Survivorship (field-level, written down)
| Field type | Rule |
|---|---|
| Identity (legal name, tax ID) | system of record wins; else most complete |
| Contact (phone, email, address) | most recently updated non-blank; keep others as secondary values if the target allows |
| Consent / opt-out / do-not-contact | most restrictive wins |
| Created date | earliest |
| Last activity | latest |
| Tags, lists, categories | union |
| Money totals (lifetime value) | recalculate after merge, don't add stored totals blindly |
| Free-text notes | concatenate with source ID prefix |
Survivor record ID: the one with most history/links in the system of record (fewer re-pointing errors), not the first in the file.

## Audit log format (`merge_log.csv`)
`merge_id, survivor_id, merged_id, field, old_value, new_value, rule, score, decided_by, decided_at`
- One row per changed field plus one row per merged record (`field = *record*`).
- Undo = reapply `old_value` for that `merge_id` and un-flag `merged_into`.

## When to use a tool instead
- CRM with native merge (keeps activities, deals, consents): feed it the reviewed pair list via its merge API/UI.
- Millions of rows or multilingual names: a dedicated entity-resolution library or service; the method above (normalise → block → score → label → threshold → review → survivorship → log) stays the same.
