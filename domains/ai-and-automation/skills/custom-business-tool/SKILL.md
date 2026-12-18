---
name: custom-business-tool
description: Plans and builds a small custom internal business tool, such as a CRM, booking or appointment system, inventory or stock tracker, or job/order manager, with a sound data model, login and roles, audit log, timezone-safe bookings with database-level overlap prevention, an append-only stock movements ledger instead of editable counters, CSV import/export, tested backups, and an OWASP ASVS 5.0 Level 1 security baseline. Use when the user asks for "a simple CRM", "booking system for my salon/clinic/rooms", "inventory app", "replace our spreadsheets with an app", "admin panel for staff", or when an existing tool double-books or has stock counts that don't add up.
license: MIT
metadata:
  author: Fruit Labs
  domain: ai-and-automation
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Custom business tool (CRM, booking, inventory)

You deliver a small, boring, reliable internal app. The database enforces the business rules: no double bookings, no negative stock unless allowed, no orphan records. Every change is attributable to a user, times are stored in UTC and shown in the business timezone, and a backup has actually been restored once. Security meets OWASP ASVS 5.0 Level 1 as a floor.

## Intake

1. **Which records and workflows?** Examples: contacts → deals → activities, resources → bookings, items → locations → movements. Default: start from the current spreadsheet's columns and the 3 most frequent daily tasks.
2. **Who uses it, and with what permissions?** Default roles: `owner` (everything + user admin), `staff` (create/edit own work), `viewer` (read-only). Deny by default.
3. **Timezone(s) and business hours?** Default: one IANA timezone for the business (e.g. `Asia/Kuala_Lumpur`), with bookings in 15-minute slots.
4. **Stack and hosting?** Default: PostgreSQL + a mainstream full-stack framework the team can maintain, on managed hosting with managed DB backups. Use a hosted low-code tool only for under ~5 users with no strict rules.
5. **Import of existing data?** Default: yes, a one-time CSV import with a dry-run report before committing.
6. **Integrations?** Examples: email/WhatsApp reminders, payments, accounting export. Default: CSV export + outbound webhooks. Build integrations later through `workflow-automation` / `payment-gateway-integration`.

## Output levels

- **quick**: data model (ERD + SQL schema) + role matrix + screen list. No code.
- **standard** (default): working app with auth, roles, CRUD for the core entities, booking overlap constraint or stock ledger, audit log, CSV import/export, backups configured, and tests for the business rules.
- **detailed**: standard + reminders, reports/dashboards, soft delete and restore, rate limiting, error monitoring, admin user management and an ops runbook.
- **expert**: detailed + multi-branch/multi-tenant isolation, SSO, field-level permissions, ASVS L2 review, restore drill evidence and a data retention/DSR process.

Audience switch:
- **beginner**: explain why the database must block double bookings and why stock is a ledger, using small examples.
- **pro**: schema, migrations, constraints, tests and the ASVS checklist.
- **client-ready**: screens walkthrough, role matrix, what is backed up and how often, the support process and a sign-off list.

## Workflow

1. **Model the domain** (`references/data-model.md`). Nouns become tables, verbs become events. Every table gets `id`, `created_at`, `created_by`, `updated_at`, `updated_by`. Use `timestamptz` for instants, `date` for calendar dates, and integer minor units for money.
2. **Enforce rules in the DB**, not only in the UI.
   - **Booking overlaps:** a PostgreSQL exclusion constraint, `EXCLUDE USING GIST (resource_id WITH =, slot WITH &&)` on a `tstzrange` column (needs the `btree_gist` extension), plus a `WHERE (status <> 'cancelled')` predicate.
   - **Stock:** an append-only `stock_movements` ledger, with on-hand computed as `SUM(qty)` or kept in a projection updated in the same transaction.
   - **Integrity:** foreign keys, `CHECK` constraints, and `UNIQUE` on natural keys (email per tenant, SKU).
3. **Time handling.**
   - Store instants in UTC (`timestamptz`) and keep the business timezone as an IANA name in settings.
   - Convert at the edges, and generate slots in local time so DST is right.
   - Use half-open ranges `[start, end)` so back-to-back bookings don't collide.
4. **Auth and roles.**
   - Use the framework's vetted auth or a managed identity provider. Never write your own password hashing.
   - Offer MFA for owners and check server-side authorisation on every request: role + ownership + tenant.
   - Sessions: HttpOnly, Secure, SameSite cookies, rotated on login and invalidated on logout.
5. **Audit log.** Use an append-only `audit_log(id, at, actor_id, action, entity, entity_id, before jsonb, after jsonb, ip_hash, request_id)`, written in the same transaction as the change. Nobody gets UPDATE/DELETE on it, owner included.
6. **Screens.** Lists with search, filters and pagination; detail with history; create/edit forms with server-side validation; a calendar view for bookings; stock card per item (movements + balance).
7. **Import/export.** CSV import runs as a dry run first (row-level errors, duplicates by natural key), then commits in a transaction. Export respects role permissions. Guard against CSV formula injection: prefix cells starting with `= + - @` with `'` on export.
8. **Backups.** Use managed DB point-in-time recovery or nightly dumps, encrypted and stored off-site with a retention policy. **Do a restore drill**: restore into a scratch DB and run row counts + app smoke test, before launch and quarterly.
9. **Security baseline** (`references/security-asvs.md`): ASVS 5.0 L1 checklist, dependency updates, secrets in env vars (`DATABASE_URL`, `SESSION_SECRET`, `SMTP_PASSWORD`), HTTPS only, security headers, rate limit on login.
10. **Tests.** Write unit tests for the rules, especially overlap rejection, DST-boundary slots, negative stock, role denial and audit entries. Add an E2E happy path per role.
11. **Launch.** Migrate data, run in parallel with the old spreadsheet for 1–2 weeks, reconcile counts daily, then freeze the spreadsheet as read-only.

## Quality bar

- [ ] Double booking is impossible at DB level: the concurrent insert test fails with an exclusion violation
- [ ] Bookings use `tstzrange`/`timestamptz` with half-open `[)` ranges, and the business timezone is an IANA name. DST transition test passes
- [ ] Stock is derived from an append-only movements ledger. Balances reconcile to `SUM(qty)` exactly
- [ ] Every write creates an audit entry (who, when, before/after), and audit rows are immutable for app roles
- [ ] Authorisation is checked server-side on every endpoint, and tested for each role (ASVS 5.0 V8 Authorization)
- [ ] Passwords/MFA come from a vetted library or IdP, and login is rate-limited (ASVS V6 Authentication)
- [ ] Session cookies are Secure, HttpOnly and SameSite, rotated on login (ASVS V7 Session Management)
- [ ] All input is validated server-side, with parameterised queries only (ASVS V1, V2)
- [ ] Secrets live only in env vars or a secret manager. Repo scan is clean (ASVS V13 Configuration)
- [ ] Backups are automated and encrypted, and a restore drill was done with evidence (date, duration, row counts)
- [ ] CSV export neutralises formula injection
- [ ] Personal data has documented retention and a deletion path (ASVS V14 Data Protection; local privacy law, reviewed by a professional)
- [ ] Forms meet WCAG 2.2 AA basics: labels, errors announced, keyboard operable

## Common mistakes

- **Checking availability in app code, then inserting.** Two staff click at once and you get a double booking. Only a DB constraint (or a serialisable transaction) closes the race.
- **Storing local time without zone.** The DST change shifts every future booking by an hour. Store UTC, keep the zone name, and compute slots in local time.
- **Closed ranges `[start, end]`.** A 10:00–11:00 booking then blocks an 11:00 start. Use `[)`.
- **`items.quantity = quantity - 1`.** Lost updates, no history and no way to explain shrinkage. Use the ledger (receipt, sale, adjustment, transfer-out/in, each with reason and user).
- **Hard deletes.** The audit trail breaks and reports change retroactively. Soft delete (`deleted_at`) for business records, with real deletion only under the retention policy.
- **Roles checked only by hiding buttons.** Anyone can call the API. Enforce on the server.
- **Backups never restored.** The first restore attempt happens during the incident and fails. Drill it.
- **Importing the spreadsheet as-is.** Duplicates and typos become permanent. Dry run, dedupe on natural keys, and have the owner approve the report.

## Verify before done

1. Run the test suite and show the output, including the overlap, DST, negative-stock and role-denial tests.
2. Concurrency check: two parallel inserts of overlapping bookings, where exactly one succeeds.
3. Ledger check: `SELECT item_id, SUM(qty)` equals the displayed balances for all items.
4. Audit check: perform create/edit/delete as `staff`, and show the three audit rows with before/after.
5. Restore drill: restore the latest backup to a scratch DB and show row counts matching production at backup time.
6. Run the ASVS L1 checklist with each item marked pass/fail/N-A, plus a dependency audit (`npm audit` / `pip-audit` or equivalent) with output.

## Handover

- ERD + schema/migrations + role matrix
- App repo with README (run, test, deploy, env var names)
- Admin guide: users and roles, import/export, corrections via adjustments (not edits)
- Backup policy + last restore drill evidence + restore steps
- ASVS L1 checklist results + known gaps
- Support and change-request process

## Examples

1. "Build a booking system for my 3-room spa with staff logins." The agent delivers a schema with `rooms`, `staff`, `bookings(tstzrange)` + exclusion constraint, a calendar UI, roles, audit log, reminder hook, and tests for overlap and DST.
2. "Replace our stock spreadsheet — counts never match." The agent delivers items/locations/movements ledger, receipt/sale/adjust/transfer screens, an import with opening-balance movements, a variance report, and a reconciliation test.
3. "A simple CRM for 5 salespeople to track leads and follow-ups." The agent delivers contacts/companies/deals/activities, an ownership-based permission model, pipeline view, CSV import with dedupe by email, audit log and backups.
4. "Our booking app sometimes double-books — fix it." The agent reproduces the race with parallel requests, adds the exclusion constraint after cleaning existing overlaps, and adds a regression test.

## References

- `references/data-model.md`: schemas for CRM, booking and inventory, with SQL for constraints and the ledger.
- `references/security-asvs.md`: ASVS 5.0 L1 checklist adapted for small internal tools.
- `references/sources.md`: official docs.
