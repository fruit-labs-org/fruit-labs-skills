# Migrations and backups

## Migration rules
1. One tool applies migrations and records them in its table; pick the one your app framework ships, or a standalone SQL-file tool (e.g. Flyway, Sqitch, dbmate). Don't mix tools.
2. Files are numbered/timestamped and immutable once applied anywhere shared. Fix mistakes with a new migration.
3. Each migration in a transaction where possible (Postgres DDL is transactional; `CREATE INDEX CONCURRENTLY` is the exception).
4. Run with `ON_ERROR_STOP` so a failure stops the run: `psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f migrations/0002_x.sql`.
5. Test on a copy of production data volume before production.
6. Write the down/rollback step, or state that the change is forward-only and how to recover (restore).

## Zero-downtime patterns (expand → migrate → contract)
| Change | Safe sequence |
|---|---|
| Add a required column | add nullable → deploy code writing it → backfill in batches → `ALTER ... SET NOT NULL` (or `CHECK (...) NOT VALID` then `VALIDATE CONSTRAINT`) |
| Add FK on big table | `ADD CONSTRAINT ... FOREIGN KEY ... NOT VALID` → `VALIDATE CONSTRAINT` (validation doesn't block writes the same way) |
| Rename column | add new → dual-write → backfill → switch reads → drop old in a later release |
| Change type | new column + backfill + switch, not in-place `ALTER TYPE` on a large hot table |
| Add index | `CREATE INDEX CONCURRENTLY` |
| Drop column/table | stop using it in code first; drop one release later |
Set `lock_timeout` (e.g. `SET lock_timeout = '5s'`) in migrations so a blocked DDL fails fast instead of queueing every query behind it.

## Backups
| Layer | What | Restores to |
|---|---|---|
| Managed PITR / WAL archiving | continuous | any moment within retention |
| `pg_dump -Fc -f db_$(date +%F).dump "$DATABASE_URL"` | logical, one database, compressed custom format | that dump's moment; selective restore of tables |
| `pg_dump -Fd -j 4 -f dumpdir` | directory format, parallel (only format that supports `-j`) | same, faster for big DBs |
| `pg_dumpall --globals-only > globals.sql` | roles and tablespaces (pg_dump doesn't include them) | cluster-level objects |

Restore test (scheduled, e.g. monthly):
```bash
createdb restore_test
pg_restore -d restore_test --no-owner db_2026-12-18.dump
psql -d restore_test -c "SELECT count(*) FROM sales_order;"   # compare with production counts at dump time
dropdb restore_test   # only the scratch DB you just created
```
- Keep at least one copy off the hosting platform/account (3-2-1 idea: 3 copies, 2 media, 1 off-site).
- Encrypt dumps at rest; restrict who can read them (they contain all personal data).
- Record: last successful backup, last restore test, restore duration (= your real recovery time).
