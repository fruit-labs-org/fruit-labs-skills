# Data and CMS

Moving, cleaning, structuring and reporting on business data: from spreadsheets and old websites into CMSs and SQL databases, and back out as dashboards people trust.
Every skill here works from written definitions, proves its result with counts and checks, and never changes the original data without a trace.

- **data-migration** (starter): Excel, old site or legacy DB → new CMS/DB with mapping doc, dry run, reconciliation, cutover, rollback and redirect map.
- **cms-setup-content-upload** (starter): WordPress, Shopify and Webflow content models and safe bulk uploads within each platform's current import rules and limits.
- **data-cleanup-dedup** (starter): normalisation, exact and fuzzy duplicate matching, reviewed merges with survivorship rules and an audit log.
- **business-dashboard-reports** (starter): KPI definitions first, then Looker Studio / Power BI / Metabase dashboards with the right charts, freshness and access control.
- **sheets-excel-automation** (starter): modern formulas, Apps Script with triggers, quotas and locks, Excel Office Scripts and Power Query.
- **business-sql-database-design** (starter): normalised PostgreSQL schemas with keys, constraints, correct types, indexes, migrations and tested backups.

Scripts (Python standard library, read-only): `skills/data-migration/scripts/` (CSV profiler, reconciliation, redirect-map linter) and `skills/data-cleanup-dedup/scripts/fuzzy_dedup.py`.
