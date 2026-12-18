# Sources (checked 2026-12-18; PostgreSQL 19 docs are "current")

- PostgreSQL wiki, "Don't Do This" (timestamptz, no money/char(n)/varchar(n)/serial, BETWEEN, NOT IN, lowercase names, trust auth): https://wiki.postgresql.org/wiki/Don%27t_Do_This
- Numeric types (numeric for money, float inexactness, identity vs serial): https://www.postgresql.org/docs/current/datatype-numeric.html
- Date/time types (timestamptz stored as UTC, original zone not retained, timetz not recommended): https://www.postgresql.org/docs/current/datatype-datetime.html
- Constraints (CHECK passes on NULL, NULLS NOT DISTINCT, PK index, FK not auto-indexed, ON DELETE actions, exclusion constraints): https://www.postgresql.org/docs/current/ddl-constraints.html
- `pg_dump` (custom/directory formats, `-j` only with directory, globals via pg_dumpall): https://www.postgresql.org/docs/current/app-pgdump.html
- Identity columns: https://www.postgresql.org/docs/current/ddl-identity-columns.html
- Indexes (types, partial, expression, multicolumn): https://www.postgresql.org/docs/current/indexes.html
- `CREATE INDEX` (CONCURRENTLY): https://www.postgresql.org/docs/current/sql-createindex.html
- `ALTER TABLE` (NOT VALID / VALIDATE CONSTRAINT): https://www.postgresql.org/docs/current/sql-altertable.html
- Continuous archiving and PITR: https://www.postgresql.org/docs/current/continuous-archiving.html
- OWASP SQL Injection Prevention Cheat Sheet (parameterised queries): https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- GDPR Article 5: https://eur-lex.europa.eu/eli/reg/2016/679/oj

Fetched and checked this session: the wiki page, numeric, datetime, constraints, pg_dump. Linked but not re-read this session: identity columns, indexes, CREATE INDEX, ALTER TABLE, PITR, OWASP (long-standing behaviour). The DDL examples were not executed (no PostgreSQL server available on the build machine); run Verify step 1 before relying on them.
