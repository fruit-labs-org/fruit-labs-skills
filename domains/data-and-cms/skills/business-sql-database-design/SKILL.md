---
name: business-sql-database-design
description: Designs a relational database for business data (customers, products, orders, invoices, bookings, inventory) in PostgreSQL or another SQL database, covering normalisation, primary and foreign keys, constraints, the right types (numeric for money, timestamptz for time, text with checks), indexes for real queries, versioned migrations and tested backups. Use when the user says "design a database", "our spreadsheet is too big", "schema for orders", "which data types", "add an index", "SQL tables for my business", "Postgres schema review", "migration script" or "how should I back up the database".
license: MIT
metadata:
  author: Fruit Labs
  domain: data-and-cms
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Business SQL and database design (PostgreSQL first)

You get a schema that keeps bad data out instead of cleaning it later: each fact stored once, every table with a key, foreign keys and check constraints enforcing the business rules, exact money, unambiguous time, indexes that match the actual queries, changes delivered as versioned migrations, and a backup that has been restored at least once. Postgres syntax is used; the principles carry to MySQL, SQL Server and SQLite with type changes.

## Intake
1. **What are the things and the events?** (customers, products / orders, payments, bookings) Default: list nouns and verbs from the user's spreadsheets or process.
2. **Top 5 questions/reports the data must answer?** Default: drive indexes and grain from them; ask if unknown.
3. **Volume and growth?** Default: design for 10× current rows; partitioning only above tens of millions of rows in one table and with a clear date filter.
4. **Who writes (app, staff via admin UI, imports) and who reads (dashboards)?** Default: app role with DML only, read-only role for reporting, migrations run by an owner role.
5. **Multi-currency, multi-time-zone, multi-tenant?** Default: store currency code with every amount, timestamps in `timestamptz`, `tenant_id` on every tenant-owned table if multi-tenant.
6. **Hosting and recovery target?** Default: managed Postgres with point-in-time recovery; plus nightly logical dump kept off-platform; restore tested.

## Output levels
- **quick**: ER sketch (tables, keys, relationships) + `CREATE TABLE` DDL.
- **standard** (default): ER diagram (Mermaid), DDL as migration `0001_init.sql`, constraints and indexes justified by queries, seed data, sample queries for the top questions, backup/restore commands.
- **detailed**: standard + roles/grants, audit columns and soft-delete policy, data dictionary, `EXPLAIN ANALYZE` on key queries with realistic data volume, migration rollback scripts.
- **expert**: detailed + partitioning/archival plan, row-level security for multi-tenant, zero-downtime migration patterns, PITR drill, monitoring (slow query log, bloat, connection count).
- **Audience switch**: `beginner` explains keys, normalisation and each constraint in plain words; `pro` gets DDL and rationale only; `client-ready` gets the ER diagram, data dictionary and a one-page "what this protects you from".

## Workflow
1. **Model entities and relationships.** One table per entity; many-to-many through a join table (`order_line`, `product_tag`). Write the ER diagram (Mermaid `erDiagram`).
2. **Normalise to 3NF**, then denormalise only with a measured reason. Each non-key column depends on the key, the whole key and nothing but the key. Repeated groups (`phone1, phone2, phone3`) → child table. Snapshot values that must not change historically (price on the order line) are not denormalisation; they're facts of the event.
3. **Keys.** Surrogate PK `bigint GENERATED ALWAYS AS IDENTITY` (not `serial`); natural keys (SKU, email, invoice number) get `UNIQUE` constraints. UUIDs when IDs are created outside the database or exposed publicly.
4. **Types** (`references/postgres-types-constraints.md`): `numeric(12,2)` for money + an ISO 4217 currency code as `text CHECK (currency ~ '^[A-Z]{3}$')`; `timestamptz` for moments; `date` for calendar dates; `text` + `CHECK` instead of `varchar(n)`/`char(n)`; `boolean`; enums as lookup tables or `CHECK (status IN (...))`.
5. **Constraints = business rules**: `NOT NULL` by default; `CHECK (quantity > 0)`; `FOREIGN KEY ... ON DELETE RESTRICT` for business records (CASCADE only for true children like order lines of a draft); `UNIQUE (tenant_id, invoice_number)`.
6. **Indexes** from the top queries: every foreign key column (not automatic in Postgres), columns in frequent `WHERE`/`JOIN`/`ORDER BY`, composite in the order the query filters; partial indexes for hot subsets. Check with `EXPLAIN (ANALYZE, BUFFERS)` on realistic volume.
7. **Migrations**: numbered SQL files (`migrations/0001_init.sql`, `0002_add_discount.sql`) applied by one tool (e.g. the app framework's migrator, Flyway, Sqitch, dbmate); never edit an applied migration; expand → backfill → contract for breaking changes. See `references/migrations-backups.md`.
8. **Security**: separate roles (owner, app, readonly); grant least privilege; no superuser for apps; `scram-sha-256` auth; credentials in env vars (`DATABASE_URL`).
9. **Backups**: managed PITR or WAL archiving + `pg_dump -Fc` nightly; `pg_dumpall --globals-only` for roles; restore into a scratch database on a schedule and run row-count checks.

## Quality bar
- [ ] Every table has a primary key; natural business identifiers have `UNIQUE` constraints.
- [ ] Schema in 3NF unless a denormalisation is documented with its reason.
- [ ] Money in `numeric` with currency code; no `float`/`real`/`money` types (PostgreSQL docs, "Don't Do This").
- [ ] Moments in `timestamptz`; no `timestamp` without time zone for events; no `timetz`.
- [ ] `text` with `CHECK` instead of `char(n)`/`varchar(n)`; lowercase snake_case names (no quoted identifiers).
- [ ] Identity columns, not `serial`.
- [ ] Foreign keys on all references, with deliberate `ON DELETE`; every FK column indexed.
- [ ] Business rules as `NOT NULL`/`CHECK`/`UNIQUE`/exclusion constraints, not only in app code.
- [ ] Queries use `>= start AND < end` for time ranges and `NOT EXISTS` instead of `NOT IN`.
- [ ] Indexes justified by named queries; verified with `EXPLAIN ANALYZE`.
- [ ] All schema changes as versioned migrations in version control.
- [ ] Roles: app role without DDL/superuser; read-only role for reporting; `trust` auth not used over TCP.
- [ ] Backup restore tested and timed; retention defined.
- [ ] Personal data columns identified; only what's needed stored (GDPR Art. 5 minimisation).

## Common mistakes
- **Spreadsheet-shaped tables.** One wide table with `product1, product2…` Fix: order + order_line.
- **Float money.** `0.1 + 0.2` rounding errors in invoices. Fix: `numeric`, round only at defined points (line, tax, total) per the business's rules.
- **Local timestamps.** DST makes an hour repeat/vanish; servers in other zones shift days. Fix: `timestamptz`, convert at display with `AT TIME ZONE '<zone>'`.
- **No constraints "for flexibility".** Orphans and negative stock appear within weeks. Fix: constraints first; relax with a migration when a real case appears.
- **Missing FK indexes.** Deleting a customer scans all orders; joins slow. Fix: index every FK column.
- **Indexing everything.** Writes slow, storage grows, unused indexes. Fix: index from queries; review `pg_stat_user_indexes` for unused ones.
- **Editing old migrations or changing prod by hand.** Environments drift. Fix: new migration every time.
- **`ALTER TABLE` that locks a busy table.** Fix: add nullable column → backfill in batches → add constraint `NOT VALID` → `VALIDATE CONSTRAINT`; `CREATE INDEX CONCURRENTLY`.
- **Backups never restored.** Fix: scheduled restore test with counts.
- **`BETWEEN` on timestamps.** Double-counts the boundary instant. Fix: half-open ranges.

## Verify before done
1. Apply migrations to an empty database from scratch: `psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f migrations/0001_init.sql` (or the tool's `migrate`) with no errors.
2. Run constraint tests: inserts that must fail (negative quantity, orphan FK, duplicate SKU) do fail; valid seed data loads.
3. Run the top queries with `EXPLAIN (ANALYZE, BUFFERS)` on generated realistic volume; show plans use the intended indexes.
4. Show a backup and a restore into a scratch DB, with row counts matching.

## Handover
- `schema.md` (ER diagram + data dictionary), `migrations/`, `seed.sql`, `queries.sql` for the top questions.
- Roles and grants script; env var names for connections.
- Backup/restore runbook with last test date and duration.
- Known trade-offs and when to revisit (volume thresholds, partitioning trigger).

## Examples
1. "We track orders in a giant spreadsheet; design a proper database." → ER model (customer, product, order, order_line, payment), DDL with constraints, migration file, import plan from the sheet.
2. "Review this Postgres schema for problems." → findings against the quality bar (types, keys, FKs, indexes, naming) with fix migrations.
3. "Our bookings table allows double bookings." → exclusion constraint on room + time range (`tstzrange`, `btree_gist`), migration with existing-conflict check first.
4. "How do we back up and restore our database?" → PITR settings, nightly `pg_dump -Fc`, globals dump, restore test script and schedule.

## References
- `references/postgres-types-constraints.md`: type choices, constraint patterns, example DDL. Read at steps 3–5.
- `references/indexing-and-queries.md`: index types, composite order, EXPLAIN, query pitfalls. Read at step 6.
- `references/migrations-backups.md`: migration rules, zero-downtime patterns, backup and restore commands. Read at steps 7–9.
- `references/sources.md`: PostgreSQL docs and wiki URLs.
