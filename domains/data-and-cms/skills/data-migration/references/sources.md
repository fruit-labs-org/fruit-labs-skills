# Sources (checked 2026-12-18)

- Google Search Central, "Site moves with URL changes" (301/308, redirect directly to final URL, keep redirects at least 1 year, avoid irrelevant redirects to home page, Change of Address only for domain changes): https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
- Shopify Help, "Using CSV files to import and export products" (UTF-8 with LF, overwrite rules, omitted option columns delete variants): https://help.shopify.com/en/manual/products/import-export/using-csv
- Webflow Help, "Import content into the CMS" (4 MB CSV, field type rules, Item ID matching for updates): https://help.webflow.com/hc/en-us/articles/33961290794771
- WP-CLI `search-replace` (`--dry-run`, serialized data handling) for rewriting old URLs in WordPress content: https://developer.wordpress.org/cli/commands/search-replace/
- PostgreSQL wiki, "Don't Do This" (timestamptz, numeric over money, NOT EXISTS over NOT IN): https://wiki.postgresql.org/wiki/Don%27t_Do_This
- PostgreSQL docs, `pg_dump` (custom format `-Fc` for backups restored with `pg_restore`): https://www.postgresql.org/docs/current/app-pgdump.html
- GDPR Article 5 (data minimisation, storage limitation): https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Python standard library `csv`, `hashlib`, `decimal` (used by the scripts): https://docs.python.org/3/library/csv.html

Not verified / practitioner judgement (no single official source): the ~50k-record threshold for big-bang vs delta sync, the 20-record spot-check sample, and the 2-week monitoring window. Treat them as starting defaults.
