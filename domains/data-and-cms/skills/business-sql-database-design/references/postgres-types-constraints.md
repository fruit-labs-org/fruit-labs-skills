# PostgreSQL types and constraints

## Type choices
| Data | Use | Don't use | Why |
|---|---|---|---|
| Surrogate key | `bigint GENERATED ALWAYS AS IDENTITY` | `serial`, `integer` for big tables | identity is SQL-standard; serial has ownership/permission quirks |
| Public/external ID | `uuid` | sequential IDs in URLs | not guessable, can be generated client-side |
| Money | `numeric(12,2)` (or scale per currency) + `currency text` | `money`, `real`, `double precision` | numeric is exact; `money` depends on `lc_monetary` locale; floats are approximate |
| Quantity | `integer` / `numeric(12,3)` for weights | float | exactness |
| Moment in time | `timestamptz` | `timestamp`, `timetz` | stored as UTC, converted to session TimeZone on output |
| Calendar date (birthday, due date) | `date` | `timestamptz` | no time zone meaning |
| Text | `text` + `CHECK (length(x) <= n)` if needed | `char(n)`, `varchar(n)` | char pads with spaces; no performance gain |
| Yes/no | `boolean NOT NULL DEFAULT false` | `'Y'/'N'` text | |
| Status | lookup table + FK, or `CHECK (status IN (...))` | Postgres `ENUM` when values change often | adding/removing enum values needs migrations with caveats |
| Flexible attributes | `jsonb` for genuinely variable data | jsonb for core fields you filter/join on | constraints and types get lost |
| Time range / booking | `tstzrange` + exclusion constraint | two columns with app-only checks | database prevents overlaps |

Note: the original time zone of a `timestamptz` input is not retained. If you need it (e.g. "local time at the store"), store the IANA zone name in a separate column.

## Constraint patterns
```sql
CREATE TABLE customer (
  customer_id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  email        text NOT NULL,
  name         text NOT NULL CHECK (length(name) BETWEEN 1 AND 200),
  created_at   timestamptz NOT NULL DEFAULT now()
);
CREATE UNIQUE INDEX customer_email_uq ON customer (lower(email));   -- case-insensitive uniqueness

CREATE TABLE product (
  product_id   bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  sku          text NOT NULL UNIQUE,
  name         text NOT NULL,
  unit_price   numeric(12,2) NOT NULL CHECK (unit_price >= 0),
  currency     text NOT NULL CHECK (currency ~ '^[A-Z]{3}$'),
  active       boolean NOT NULL DEFAULT true
);

CREATE TABLE sales_order (
  order_id     bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  customer_id  bigint NOT NULL REFERENCES customer ON DELETE RESTRICT,
  status       text NOT NULL DEFAULT 'draft'
               CHECK (status IN ('draft','placed','paid','shipped','cancelled')),
  currency     text NOT NULL CHECK (currency ~ '^[A-Z]{3}$'),
  placed_at    timestamptz,
  CHECK (status = 'draft' OR placed_at IS NOT NULL)
);
CREATE INDEX ON sales_order (customer_id);

CREATE TABLE order_line (
  order_id     bigint NOT NULL REFERENCES sales_order ON DELETE CASCADE,
  line_no      integer NOT NULL CHECK (line_no > 0),
  product_id   bigint NOT NULL REFERENCES product ON DELETE RESTRICT,
  quantity     integer NOT NULL CHECK (quantity > 0),
  unit_price   numeric(12,2) NOT NULL CHECK (unit_price >= 0),  -- snapshot at time of order
  PRIMARY KEY (order_id, line_no)
);
CREATE INDEX ON order_line (product_id);
```

## Rules worth remembering
- A `CHECK` passes when the expression is NULL; add `NOT NULL` where needed.
- `UNIQUE` treats NULLs as distinct by default; use `UNIQUE NULLS NOT DISTINCT` when one NULL should be the only NULL.
- A table has at most one primary key; it creates a unique B-tree index automatically.
- Foreign keys do **not** create an index on the referencing column: add it.
- `ON DELETE`: `NO ACTION` (default, can be deferred), `RESTRICT` (immediate), `CASCADE`, `SET NULL`, `SET DEFAULT`. Business records (customers, invoices) → RESTRICT and soft-delete/archive; dependent detail rows → CASCADE.
- Exclusion constraint against double booking (needs `CREATE EXTENSION btree_gist` for the equality part):
```sql
CREATE TABLE booking (
  booking_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  room_id    bigint NOT NULL REFERENCES room,
  during     tstzrange NOT NULL,
  EXCLUDE USING gist (room_id WITH =, during WITH &&)
);
```
- Names: lowercase `snake_case`, singular or plural consistently; avoid reserved words (`order`, `user`) as table names.

## Normalisation quick test
- 1NF: no repeating groups or lists in a cell (`"red, blue"`).
- 2NF: in composite-key tables, no column depends on only part of the key (product name in `order_line` → belongs in `product`).
- 3NF: no column depends on another non-key column (customer city in `sales_order` → belongs in customer/address).
- Event snapshots (price, address at time of shipping) are kept on purpose: they are historical facts.
