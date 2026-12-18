# Data model and migrations

## Schema rules
- Primary keys: `uuid` (v7 if your stack generates it; time-ordered, index-friendly) or `bigint identity`. Expose UUIDs, not sequential IDs, in URLs.
- `created_at timestamptz not null default now()`, `updated_at timestamptz` (set in app or trigger).
- Money: integer minor units (`amount_cents bigint`) + `currency char(3)`. Never `float`/`real`.
- Enums: Postgres enum or `text` + check constraint; text+check is easier to migrate.
- Index every foreign key; composite `(organization_id, created_at desc)` for tenant lists.
- Unique constraints enforce business rules (`unique(organization_id, slug)`), not just app code.
- `jsonb` for genuinely flexible data only; query keys you filter on become columns.

## Multi-tenancy options
| Option | Use when |
|---|---|
| Shared tables + `organization_id` (default) | Most SaaS; simple ops |
| + Postgres Row-Level Security | Defence in depth, or SQL access by other tools; set `app.org_id` per transaction |
| Schema per tenant / DB per tenant | Strict isolation contracts, few large tenants |

## Migration workflow
1. Change schema file.
2. Generate: `npx drizzle-kit generate` or `npx prisma migrate dev --name <change>`.
3. Read the SQL. Look for `DROP`, type changes, `NOT NULL` without default on big tables.
4. Commit schema + migration together.
5. Deploy applies: `npx drizzle-kit migrate` or `npx prisma migrate deploy` (pre-deploy command).
6. Never `drizzle-kit push` / `prisma db push` against staging or production.

## Zero-downtime pattern (expand → migrate → contract)
1. Add new column nullable / new table. Deploy.
2. Backfill in batches (`update ... where id in (select ... limit 5000)`). Dual-write in app.
3. Switch reads. Deploy.
4. Add constraints (`NOT NULL`, `VALIDATE CONSTRAINT`), drop old column in a later release.
- `CREATE INDEX CONCURRENTLY` on large tables (can't run inside a transaction block — mark the migration accordingly).

## Seed data
- `scripts/seed.ts`: idempotent, one org, one user per role, realistic volumes (≥ 1k rows on main lists) to surface pagination and index problems.

## Dev database
```bash
docker run -d --name app-pg -e POSTGRES_PASSWORD=dev -p 5432:5432 postgres:18
export DATABASE_URL=postgres://postgres:dev@localhost:5432/postgres
```
Tests use a separate DB (`DATABASE_URL_TEST`) reset per run.
