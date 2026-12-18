# Data models (PostgreSQL)

Conventions: `id bigint generated always as identity` (or UUIDv7), and audit columns on every table:

```sql
created_at timestamptz not null default now(),
created_by bigint references app_user(id),
updated_at timestamptz,
updated_by bigint references app_user(id),
deleted_at timestamptz
```

## Settings and users
```sql
create table business_settings (
  id smallint primary key default 1 check (id = 1),
  timezone text not null,            -- IANA name, e.g. 'Asia/Kolkata'
  currency char(3) not null,         -- ISO 4217
  slot_minutes int not null default 15 check (slot_minutes > 0)
);
create table app_user (
  id bigint generated always as identity primary key,
  email text not null unique,
  role text not null check (role in ('owner','staff','viewer')),
  is_active boolean not null default true
);
```

## Booking: overlap-proof
```sql
create extension if not exists btree_gist;
create table resource (id bigint generated always as identity primary key, name text not null);
create table booking (
  id bigint generated always as identity primary key,
  resource_id bigint not null references resource(id),
  customer_id bigint not null,
  slot tstzrange not null check (lower(slot) < upper(slot) and not lower_inf(slot) and not upper_inf(slot)),
  status text not null default 'confirmed' check (status in ('pending','confirmed','cancelled','no_show','done')),
  exclude using gist (resource_id with =, slot with &&) where (status <> 'cancelled')
);
-- insert with half-open range: '[2026-03-29 09:00+08, 2026-03-29 10:00+08)'
```
- Ranges are half-open `[)` by default in the constructor `tstzrange(a, b)`, so back-to-back bookings are allowed.
- Cancelled bookings drop out of the constraint and free the slot.
- To add a buffer (cleaning time), store `slot` including the buffer, or add a second generated range.
- For multi-resource bookings (room + therapist), use one row per resource inside one transaction. Both constraints must pass.
- Before adding the constraint to an existing table, find current overlaps and resolve them:
  ```sql
  select a.id, b.id from booking a join booking b
    on a.resource_id=b.resource_id and a.id<b.id and a.slot && b.slot
   where a.status<>'cancelled' and b.status<>'cancelled';
  ```
- **Slot generation:** iterate local wall-clock times in the business timezone, convert each to `timestamptz`, and skip non-existent DST times. Never add a fixed number of seconds to UTC "days".

## Inventory: movements ledger
```sql
create table item (id bigint generated always as identity primary key, sku text not null unique, name text not null, allow_negative boolean not null default false);
create table location (id bigint generated always as identity primary key, name text not null unique);
create table stock_movement (
  id bigint generated always as identity primary key,
  item_id bigint not null references item(id),
  location_id bigint not null references location(id),
  qty numeric(14,3) not null check (qty <> 0),       -- + in, - out
  kind text not null check (kind in ('opening','receipt','sale','return','adjustment','transfer_in','transfer_out','write_off')),
  reason text,
  ref_type text, ref_id text,                         -- e.g. purchase order, sale
  transfer_group uuid,                                -- pairs transfer_out/transfer_in
  at timestamptz not null default now(),
  created_by bigint not null references app_user(id)
);
create index on stock_movement (item_id, location_id, at);
-- balance
select item_id, location_id, sum(qty) as on_hand from stock_movement group by 1,2;
```
- Never UPDATE or DELETE movements. Fix mistakes with a reversing movement (`adjustment` with a reason).
- **Negative stock guard:** in the same transaction, lock the item-location row of a `stock_balance` projection (`select … for update`), check `on_hand + qty >= 0` unless `allow_negative`, insert the movement, and update the projection.
- **Stock take:** record counted quantities, then post `adjustment` movements for the differences. Report variance by reason.
- **Valuation** (FIFO or weighted average) is an accounting decision. Agree it with the accountant before building cost reports.

## CRM
```sql
company(id, name, domain unique nulls not distinct ...)
contact(id, company_id, name, email, phone, owner_id, consent_marketing boolean, consent_at timestamptz)
deal(id, contact_id, company_id, stage, amount_minor bigint, currency char(3), owner_id, expected_close date)
activity(id, deal_id, contact_id, kind check (kind in ('call','email','meeting','note','task')), due_at timestamptz, done_at timestamptz, owner_id)
```
- Dedupe contacts on normalised email (lower-case, trimmed) and phone (E.164).
- Keep stage history: `deal_stage_change(deal_id, from_stage, to_stage, at, by)` for pipeline reporting.

## Audit log
```sql
create table audit_log (
  id bigint generated always as identity primary key,
  at timestamptz not null default now(),
  actor_id bigint references app_user(id),
  action text not null,             -- create/update/delete/login/export/import
  entity text not null, entity_id text,
  before jsonb, after jsonb,
  request_id text
);
revoke update, delete on audit_log from app_role;   -- app_role = the DB role the app connects as
```
Redact secrets and unnecessary personal fields from `before`/`after`.
