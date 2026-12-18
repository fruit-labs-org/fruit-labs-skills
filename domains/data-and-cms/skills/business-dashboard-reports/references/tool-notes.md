# Tool notes (checked 2026-12-18)

## Picking the tool
| Situation | Pick | Why |
|---|---|---|
| Data in Google Sheets/BigQuery/GA4, small team, light security | Looker Studio | native connectors, simple sharing |
| Microsoft 365 org, need modelling + row-level security | Power BI | semantic model, DAX, RLS with Entra ID |
| SQL database, team comfortable with SQL, want self-hosting option | Metabase | questions on SQL, group permissions |
| Spreadsheet-sized, one viewer | a well-built Sheet/Excel pivot may be enough | no new tool to maintain |

## Looker Studio
- Data freshness (per data source → Data freshness): Google Sheets default 15 min (options 1 h, 4 h, 12 h); Google Analytics default 12 h (1 h, 4 h); BigQuery/MySQL/PostgreSQL/SQL Server/Cloud SQL etc. 1–12 h or 1–50 min; Google ads/measurement products refresh every 12 h and can't be changed.
- Manual refresh: editors use More options → Refresh data; viewers only if "Viewer data refresh" is enabled; one-minute cooldown; embedded reports can't be refreshed manually.
- Credentials: data source "owner's credentials" shows viewers everything the owner can see; "viewer's credentials" requires each viewer to have source access. Choose per audience.
- Performance: pre-aggregate in BigQuery/SQL or a summary Sheet tab; blends and many calculated fields slow reports.

## Power BI
- Model: Power Query for shaping (keep query folding where the source supports it: steps that fold run at the source; CSV/Excel don't fold), star schema, measures in DAX.
- RLS: define roles in Power BI Desktop (Modeling → Manage roles) with DAX filters, e.g. `[UserEmail] = USERPRINCIPALNAME()` over a user-mapping table; assign members (people or Entra security/mail-enabled groups, not Microsoft 365 groups) in the service; validate with Test as role.
- RLS applies only to workspace Viewers; Admin, Member, Contributor see everything. Roles are additive across memberships. Service principals can't be added to roles (embedding uses EffectiveIdentity).
- RLS restricts rows, not columns; use object-level security for columns.
- Test as role uses your identity for dynamic RLS; test B2B guests with real guest accounts.

## Metabase
- Caching policies: Duration and Schedule (Pro/Enterprise), Adaptive (by average query time), or Don't cache. Precedence: question > dashboard > database > default.
- Permissions attach to groups (everyone is in "All users"); a person gets the most permissive access across their groups, so lock down "All users" first. Data permissions (view data, create queries, download results…) per database/schema/table; collection permissions decide who sees/edits questions and dashboards. Give business users view access, not native SQL query creation on production.
- Point Metabase at a read replica or reporting schema with a read-only database user (`METABASE_DB_USER`-style env var for credentials).

## Scheduled reports
- Send to groups/distribution lists maintained by the business, not to personal addresses written into docs.
- Include the date range and "data as of" in the subject/body.
- Prefer links (access-controlled) over attachments for sensitive data.
