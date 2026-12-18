# Validation and reconciliation checklist

Run after every dry run and again at cutover. Save outputs; they are the proof.

## 1. Completeness
- [ ] Row count per entity: source = target + rejected (exceptions) − intentional exclusions.
- [ ] Key coverage: every source key present in target (`reconcile_csv.py` "missing in target" = 0).
- [ ] No unexpected keys in target (test data, double loads).
- [ ] No duplicate keys either side.

## 2. Accuracy
- [ ] Control totals on money/quantity columns equal (sum, and count of non-blank).
- [ ] Per-column equality for mapped columns after the agreed transform (script compares).
- [ ] Order-independent fingerprint: `csv_profile.py` fingerprint of a canonical export is identical across two runs of the transform (proves determinism).
- [ ] Min/max per date and numeric column match expectations (catches DD/MM swaps: max day ≤ 12 is a red flag; values in 1900 or 1970 are parse failures).
- [ ] Character check: search target for `Ã`, `â€`, `&amp;amp;`, `\u00` (encoding or double escaping).

## 3. Referential integrity
SQL patterns (Postgres; adapt names):
```sql
-- children whose parent is missing (orphans)
SELECT c.id FROM order_line c LEFT JOIN orders p ON p.id = c.order_id WHERE p.id IS NULL;
-- parents that lost all children (if every order must have lines)
SELECT o.id FROM orders o WHERE NOT EXISTS (SELECT 1 FROM order_line l WHERE l.order_id = o.id);
-- control total by group, compare to source pivot
SELECT date_trunc('month', created_at) m, count(*), sum(total) FROM orders GROUP BY 1 ORDER BY 1;
```
For CMS targets without SQL: export both collections, then check every reference value exists in the referenced export's slug/ID column.

## 4. Spot checks (human or agent, field by field)
- 20 random records (seeded random so it is repeatable) plus the edge cases: longest text, most variants/children, oldest, newest, non-ASCII names, blank optional fields.
- Compare rendered output for CMS pages: headings, images, links, embeds, tables.

## 5. Web-specific
- [ ] Every old URL with traffic or backlinks has a redirect or is intentionally 410.
- [ ] `check_redirects.py` clean; then fetch a sample: `curl -sI https://<old-host>/<path>` → 301/308, `Location` final, final URL 200.
- [ ] Internal links in content rewritten to new URLs (search content for the old domain/paths).
- [ ] Canonicals, hreflang, robots meta, titles and meta descriptions carried over.
- [ ] New sitemap lists only 200, canonical URLs.

## 6. Sign-off record
| Check | Result | Evidence file | Signed by (role) | Date |
|---|---|---|---|---|
