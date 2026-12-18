---
name: cms-setup-content-upload
description: Sets up a WordPress, Shopify or Webflow content model and bulk-uploads content into it safely, using WP-CLI or the WordPress REST API, the Shopify product CSV or Admin GraphQL API (productSet, bulk operations), and Webflow CMS CSV import or the Data API, within each platform's current limits. Use when the user says "upload our products to Shopify", "bulk import posts into WordPress", "fill the Webflow CMS from a spreadsheet", "set up the CMS collections", "product CSV", "import failed", "WP-CLI import" or "add 500 items to the CMS".
license: MIT
metadata:
  author: Fruit Labs
  domain: data-and-cms
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# CMS setup and bulk content upload (WordPress, Shopify, Webflow)

You get a content model that fits the content (types, fields, references, slugs), an upload file or script in the platform's exact format, a 5-item test import, the full import with a log, and a check that what's live matches the source. The bar: no silent data loss (platforms delete or blank fields on some imports), every item has a stable slug/handle and legacy ID, images have alt text, and the job can be re-run as an update without making duplicates.

## Intake
1. **Platform and plan/version?** Default: ask; limits differ by plan (Webflow CMS items/collections, Shopify variant creation throttle).
2. **Create only, or update existing items too?** Default: upsert keyed on handle/slug (Shopify, WordPress) or Webflow Item ID from an export.
3. **Content types and fields?** Default: derive from the source columns; propose a model before building.
4. **Where do images live?** Default: public HTTPS URLs that the platform can fetch; otherwise upload first and map the resulting URLs/IDs.
5. **Publish on import or stage as drafts?** Default: drafts/unpublished, then publish after review.
6. **Access method?** Default: admin UI CSV import for < ~1,000 simple items; API/CLI script for larger, recurring or relational loads.

## Output levels
- **quick**: a correctly formatted import file and the click path to import it.
- **standard** (default): content model doc, import file or script, 5-item test, full import log, post-import check.
- **detailed**: standard + idempotent re-runnable script with rate-limit handling, references resolved in a second pass, media pipeline, rollback (export before import).
- **expert**: detailed + scheduled sync from a source of truth, monitoring of failures, localisation and SEO fields, editor guide.
- **Audience switch**: `beginner` gives click-by-click steps; `pro` gives the script and the edge cases; `client-ready` adds an editor-facing guide to the new content model.

## Workflow
1. **Export first (backup + current state).** WordPress: `wp db export backup.sql` and `wp export`; Shopify: Products → Export (all products, CSV); Webflow: export each collection to CSV (it includes Item IDs needed for updates). Never import into a store/site you can't restore.
2. **Model the content** (see `references/content-modeling.md`): one type per real-world thing, references instead of repeated text, slugs stable, SEO fields, alt text fields. In Webflow create collections and fields before import; in WordPress register custom post types/fields (in code or a fields plugin) before import; in Shopify use metafield definitions for extra product data.
3. **Build the upload file/script** in the platform's exact format: `references/platform-recipes.md` has the column rules and commands per platform. Profile the input first (`data-migration/scripts/csv_profile.py`).
4. **Test with 5 items** including the hardest ones (most variants, longest text, non-ASCII, missing image). Inspect each in the admin and on the front end.
5. **Full import.** Shopify CSV: tick "Overwrite products with matching handles" only when updating, and include all option columns. Webflow CSV: ≤ 4 MB per file, split larger files; use "Link and update matching items" with Item IDs from an export. WordPress: WP-CLI loop or REST script with application password over HTTPS.
6. **Second pass for references and media** if the platform needs targets to exist first (Webflow reference fields match by slug; WordPress featured images need attachment IDs).
7. **Verify**: export again and reconcile counts/keys/fields against the source (`data-migration/scripts/reconcile_csv.py`), then publish.

## Quality bar
- [ ] Backup/export taken before import and restorable.
- [ ] Content model documented; every field has a purpose, type and editor help text.
- [ ] Files are UTF-8 (Shopify: UTF-8 with LF line endings).
- [ ] Shopify: required columns present (Title; URL handle when variants or updating); option columns included whenever variant data is present; no file with both `Barcode` and `Barcodes`; packed dimension columns all filled or all blank.
- [ ] Shopify: ≤ 3 options per product; ≤ 250 images per product; variants within the store's per-product limit.
- [ ] Webflow: CSV ≤ 4 MB; Number fields plain numbers (no commas/symbols); image fields direct URLs ending in a supported extension; colour hex with `#`; Option field ≤ 100 unique values; File fields uploaded manually; item total within the plan limit.
- [ ] Webflow API scripts stay within the plan's rate limit (60 or 120 requests/min by plan) and ≤ 100 items per bulk create call.
- [ ] WordPress REST: HTTPS + application password (WP ≥ 5.6), `per_page` ≤ 100, paging via `X-WP-TotalPages`.
- [ ] Every item has a stable slug/handle and a stored legacy ID.
- [ ] Every image has alt text (WCAG 2.2 SC 1.1.1 Non-text Content).
- [ ] Post-import export reconciles with source (counts, keys, key fields).

## Common mistakes
- **Shopify CSV deletes variants.** Omitting `Option1 name`/`Option1 value` on update creates a default variant and deletes existing ones; changing an option value recreates variant IDs (breaks inventory links, apps). Fix: always include option columns; never rename option values in a bulk update without planning.
- **Blank cell ≠ omitted column (Shopify).** A blank non-required cell overwrites with blank; an omitted column leaves values alone. Fix: drop columns you're not changing.
- **Webflow references import as blanks.** Plain text is slugified and matched; items with custom slugs don't match. Fix: put the referenced item's slug in the cell; import referenced collections first.
- **Webflow Number fields fail on `1,200`.** Fix: clean to `1200` before import.
- **Duplicates on re-run.** Fix: upsert by handle/slug/Item ID; never "create" twice.
- **Images hotlinked to the old site.** They break when it's switched off. Fix: let the platform fetch and re-host them, then check no old-domain URLs remain.
- **REST API scripts over HTTP or with a full admin password.** Fix: application passwords over HTTPS, least-privilege user, secrets in env vars (`WP_APP_PASSWORD`, `SHOPIFY_ADMIN_TOKEN`, `WEBFLOW_API_TOKEN`).
- **Building new Shopify integrations on REST.** REST Admin API is legacy since 2024-10-01; new public apps must use GraphQL since 2025-04-01. Fix: use GraphQL (`productSet`, bulk operations).
- **Importing straight to published.** Fix: drafts first, review, then publish.

## Verify before done
1. Show the 5-item test results (screenshots or admin/API readback of each field).
2. Show the import log/summary (created, updated, failed counts) and the failures file.
3. Re-export and run `reconcile_csv.py` against the source; show `RESULT: RECONCILED` or explain each difference.
4. Spot-check 10 live pages: images load from the new host, alt text present, links not pointing to the old domain.

## Handover
- Content model doc and editor guide (what each field is for, character limits).
- Import file(s) or script + README with the exact command and env var names.
- Pre-import backup/export location; import log; reconciliation output.
- List of manual steps left (e.g. Webflow File fields, publishing schedule).

## Examples
1. "Here's our product sheet with sizes and colours, get it into Shopify." → Shopify CSV with handles, options and variant rows, 5-product test, full import, reconcile.
2. "Import 300 blog posts from a spreadsheet into WordPress with categories and featured images." → WP-CLI script: create terms, create posts as drafts, sideload images, set featured image, store legacy ID meta.
3. "Set up a Webflow CMS for our team, locations and services and fill it from Airtable CSVs." → collection design with references, import order, CSVs within 4 MB, slug-based references, check against plan limits.
4. "The Shopify import wiped our variants, what happened?" → diagnosis against the overwrite rules, restore from export, corrected CSV.

## References
- `references/platform-recipes.md`: exact formats, commands and limits for WordPress, Shopify and Webflow. Read at step 3.
- `references/content-modeling.md`: how to design types, fields, references, slugs and SEO fields. Read at step 2.
- `references/sources.md`: official docs with URLs.
- Related skills: `data-migration` (whole-site moves, redirects), `data-cleanup-dedup` (clean the source first).
