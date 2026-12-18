# Indexing and query habits

## Index decision guide
| Query shape | Index |
|---|---|
| `WHERE customer_id = $1` (FK lookup, joins) | B-tree on `customer_id` |
| `WHERE tenant_id = $1 AND created_at >= $2 ORDER BY created_at DESC` | composite `(tenant_id, created_at)`: equality columns first, then range/sort column |
| `WHERE lower(email) = lower($1)` | expression index on `lower(email)` |
| Hot subset: `WHERE status = 'open'` on a mostly-closed table | partial index `... WHERE status = 'open'` |
| `jsonb` containment `@>` | GIN on the jsonb column |
| Full-text search | GIN on a `tsvector` (generated column) |
| Range overlap (`&&`) | GiST |
| Very large append-only time-series, range scans by time | BRIN on the timestamp |

Rules:
- Index every foreign key column.
- A composite index `(a, b)` serves `WHERE a = …` and `WHERE a = … AND b …`, not `WHERE b = …` alone.
- Each index slows writes and costs storage; drop ones with `idx_scan = 0` in `pg_stat_user_indexes` after a representative period.
- Build on busy tables with `CREATE INDEX CONCURRENTLY` (can't run inside a transaction block; check for an INVALID index if it fails).

## Reading plans
```sql
EXPLAIN (ANALYZE, BUFFERS) SELECT ...;
```
- Look for `Seq Scan` on large tables with selective filters → missing/unused index.
- Estimated vs actual rows far apart → run `ANALYZE`, check stats.
- Test with realistic volume (`generate_series` to make test data); plans on 100 rows mean nothing.

## Query habits (PostgreSQL wiki "Don't Do This")
- Time ranges: `created_at >= '2026-11-01' AND created_at < '2026-12-01'`, not `BETWEEN`.
- Anti-joins: `WHERE NOT EXISTS (SELECT 1 FROM … WHERE …)`, not `NOT IN (subquery)` (NULL makes NOT IN return nothing).
- Report by local day: `date_trunc('day', created_at AT TIME ZONE '<zone>')`.
- Don't wrap indexed columns in functions in `WHERE` unless an expression index matches.
- Paginate large lists with keyset (`WHERE (created_at, id) < ($1, $2) ORDER BY created_at DESC, id DESC LIMIT 50`), not big `OFFSET`s.
- Parameterise every query from apps (no string concatenation): prevents SQL injection (OWASP).

## Reporting access
- Give dashboards a read-only role, ideally on a replica or reporting schema of views.
- Build views at a known grain (one row per order, per order line, per customer-day) so BI tools don't re-implement logic.
