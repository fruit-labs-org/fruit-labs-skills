# Platform recipes (checked 2026-12-18; re-check limits before big jobs)

## Choosing the path
| Volume / shape | WordPress | Shopify | Webflow |
|---|---|---|---|
| < ~1,000 simple items, one-off | WP All Import-type plugin or WXR via `wp import` | Admin CSV import | Designer/CMS CSV import |
| Larger, relational, recurring | WP-CLI script on the server, or REST from outside | Admin GraphQL `productSet`, or bulk operations (JSONL) | Data API v2 bulk endpoints |
| Updates to existing items | match on slug or stored `legacy_id` meta | match on URL handle | CSV with Item IDs from an export, or API by item ID |

## WordPress
**WP-CLI (on the server, fastest, no HTTP limits)**
```bash
wp db export backup-$(date +%F).sql            # backup first
wp term create category "Kitchen" --slug=kitchen --porcelain
# create one post per row; body from a file; meta as JSON
id=$(wp post create body/0042.html --post_type=post --post_title="Title" \
     --post_name=steel-bottle --post_status=draft \
     --meta_input='{"legacy_id":"0042"}' --porcelain)
wp media import https://<old-host>/img/0042.jpg --post_id="$id" \
     --alt="Steel bottle on a desk" --featured_image --porcelain
wp import export.xml --authors=mapping.csv     # WXR file (needs WordPress Importer plugin)
wp search-replace 'https://<old-host>' 'https://<new-host>' --dry-run   # then without --dry-run
```
- `wp post create` defaults to `draft` status and `post` type; `--porcelain` prints the new ID.
- `wp media import` accepts URLs (downloaded then sideloaded); `--featured_image` needs `--post_id`.
- `wp import --authors` takes `create`, `mapping.csv` or `skip`; `--skip=attachment` skips media; `--rewrite_urls` needs WordPress Importer ≥ 0.9.1.
- `search-replace` handles PHP-serialized data; always `--dry-run` first; `--export` writes SQL instead of changing the DB.

**REST API (from outside)**
- Auth: Application Passwords (WP ≥ 5.6), generated on the user's profile; Basic auth over HTTPS only: `curl --user "$WP_USER:$WP_APP_PASSWORD" https://<host>/wp-json/wp/v2/posts`.
- Create: `POST /wp-json/wp/v2/posts` with `title`, `content`, `status`, `slug`, `categories` (IDs), `featured_media` (attachment ID). Upload media first via `POST /wp-json/wp/v2/media`.
- List: `per_page` max 100; totals in `X-WP-Total` / `X-WP-TotalPages` headers.
- Custom post meta is only writable over REST if registered with `show_in_rest`.

## Shopify
**Product CSV (admin import)**: UTF-8, LF line endings, comma separated, header row first.
- New products: `Title` required; `URL handle` required when adding variants. Updates: `URL handle` + `Title`.
- Rows: first row of a product carries all product fields + first image; following rows carry `URL handle` + variant/option fields and/or one extra image per row (`Product image URL`, `Image position`, `Image alt text`).
- Up to 3 options (`Option1 name`/`Option1 value`, …); up to 250 images per product; default variant limit 2048 per product (GraphQL docs).
- Other headers: `Description`, `Vendor`, `Product category`, `Type`, `Tags`, `Collection` (import only), `Status`, `Published on online store`, `SKU`, `Barcodes`, `Price`, `Compare-at price`, `Cost per item`, `Inventory quantity`, `Weight value (grams)`, `SEO title`, `SEO description`, `Variant image URL`, metafields as `product.metafields.<namespace>.<key>`.
- Overwrite rules: "Overwrite products with matching handles" updates; unticked = matching handles ignored. Blank cell overwrites with blank; omitted column = unchanged. Omitting option columns deletes existing variants. CSV can't bulk-delete.
- Legacy headers still accepted; a file may not contain both `Barcode` and `Barcodes`; a column named `Category` imports as Collection.
- Note: the help page does not state a file size limit (third-party sources often quote 15 MB, unverified); split large catalogues anyway.

**Admin GraphQL API**
- REST Admin API is legacy since 2024-10-01; new public apps GraphQL-only since 2025-04-01.
- `productSet`: create/update a product with options, variants, metafields in one call. List fields are *synced*: entries missing from the input are deleted. Use `synchronous: false` if timing out, then poll `productOperation`.
- Bulk import: JSONL (one line of variables per mutation) uploaded via `stagedUploadsCreate` (`resource: BULK_MUTATION_VARIABLES`), then `bulkOperationRunMutation`. JSONL ≤ 100 MB; each operation must finish within 24 h; from API version 2026-01 up to 5 concurrent bulk mutations per shop per app (earlier: one at a time). Results JSONL line order matches input.
- Rate limits are cost-based per plan; back off ~1 s on throttling. After 500,000 variants a store can create at most 10,000 new variants/day (not on Plus).
- Token in env var `SHOPIFY_ADMIN_TOKEN`; never in code.

## Webflow
**CMS CSV import**
- File ≤ 4 MB; item count limited by plan; header row doesn't count.
- Plan limits changed in 2026: the Premium site plan (merged CMS + Business) includes 20,000 CMS items and 40 collections; check the site's actual plan on the pricing page.
- Field rules: Name/Slug plain text < 256 chars; Image = direct URL with supported extension (no responsive variants generated on import); Multi-image = URLs separated by `;`; Video = YouTube/Vimeo URLs only; Number = plain numbers only; Switch = exactly two unique values; Color = names, `#hex` or RGBA; Option ≤ 100 unique values; File = not importable (upload manually); Reference = plain text (slugified and matched) or custom slug; Multi-reference = values separated by `;`.
- Unmatched required reference → item imports as Draft with blank reference; unmatched optional reference → Staged for publish with blank reference.
- Updates: export first to get Item IDs, then "Link and update matching items and import remaining as new". Backups restored from before 2024-03-25 refresh IDs and break matching.

**Data API v2**
- Rate limits: 60 requests/min (Starter, Basic), 120 (CMS, eCommerce, Business), custom (Enterprise). Respect `Retry-After` on 429.
- Bulk create: `POST https://api.webflow.com/v2/collections/{collection_id}/items/insert`, up to 100 items per request (counting locale variants); `isDraft` defaults to `true`.
- Site publish is rate limited (one successful publish per minute).
- Token in env var `WEBFLOW_API_TOKEN` with only CMS scopes.

**Display limits to design around:** a page can have up to 40 collection lists (10 nested, 3 levels deep); a list shows up to 100 items, use pagination beyond that.
