# Content modeling guide

## Rules
1. **One type per real thing** (Product, Article, Author, Location, Service). If two "types" differ only by a label, use one type plus an Option/category field.
2. **Reference, don't repeat.** Author bio typed into every post → Author collection referenced by posts. Repeated text drifts.
3. **Fields hold data, not layout.** "Hero subtitle line 2" fields age badly. Name fields by meaning (`summary`, `price_note`).
4. **Stable identifiers.** Slug/handle decided once, from the old URL if SEO matters. Store `legacy_id` on every item.
5. **Required means required.** Mark the fields without which the page breaks (title, slug, main image + alt). Everything else optional with a sensible default.
6. **Limits up front.** Character limits for titles (fit the design and search snippets), image aspect ratios and minimum sizes, allowed rich-text elements.
7. **SEO and sharing fields per type:** SEO title, meta description, social image, canonical override (only if needed).
8. **Accessibility fields:** alt text next to every image field; captions/transcripts for video.

## Platform fit
| Need | WordPress | Shopify | Webflow |
|---|---|---|---|
| Custom type | custom post type (code or fields plugin) | products/collections; other data in metaobjects | collection |
| Extra fields | post meta (register with `show_in_rest` for API) | metafield definitions | collection fields |
| Relationships | taxonomies, relationship fields | product references in metafields | reference / multi-reference |
| Many items | scales with hosting | catalogue-oriented, variant limits per product | plan-capped item and collection counts |

## Decision guide
- Taxonomy vs reference: use a taxonomy/category when the thing has no page of its own and only filters; use a referenced type when it has its own content (bio, address, image).
- Webflow: when items will exceed the plan cap, either move high-volume data elsewhere (and keep Webflow for marketing pages) or check higher plans before building.
- Shopify: product options are for purchasable variations only (size, colour); descriptive specs go to metafields.

## Model sign-off sheet
| Type | Field | Type | Required | Limit | Help text for editors | Source column |
|---|---|---|---|---|---|---|
