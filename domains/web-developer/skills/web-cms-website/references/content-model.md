# Content model

## Collections

**Posts**
| Field | Type | Rules |
|---|---|---|
| title | text | required, ≤ 120 |
| slug | text | required, unique, lowercase-kebab, auto from title, editable; keep `previousSlugs[]` for 301s |
| excerpt | textarea | ≤ 300, used for cards and meta description fallback |
| coverImage | upload → Media | required alt on Media |
| body | rich text | H2–H4 only, links, lists, quote, code, image, embed (allow-listed providers) |
| author | relation → Authors | required |
| categories | relation → Categories (many) | |
| publishedAt | date | required when status = published; supports scheduling |
| status | select draft/published | drafts via CMS versions |
| seo | group: metaTitle ≤ 60, metaDescription ≤ 160, ogImage, noindex | fall back to title/excerpt/cover |

**Pages**: title, slug, layout (array of allowed blocks), seo.
**Authors**: name, slug, bio, avatar (alt), links.
**Categories**: name, slug, description.
**Media**: file, alt (required, ≤ 150), caption, credit; generate sizes (e.g. 480/960/1600 w) and modern formats.
**Settings (global)**: site name, logo, default OG image, nav items (≤ 7), footer links, social profiles, analytics ID.
**Redirects**: from, to, type (301/302) — editors can fix broken links.

## Blocks for Pages (keep small)

Hero, RichText, ImageWithText, CTA, FAQ (renders `<details>` + optional `FAQPage` JSON-LD), Gallery, Testimonials, ContactForm (reference to the shared form component).

## Access rules (Payload-style pseudocode)

```ts
read:   ({ req }) => req.user ? true : { status: { equals: 'published' } },
create: ({ req }) => ['admin','editor'].includes(req.user?.role),
update: ({ req }) => req.user?.role === 'admin' || req.user?.role === 'editor',
delete: ({ req }) => req.user?.role === 'admin',
```

Users collection: only admin can create/update roles; a user cannot raise their own role (field-level access on `role`).

## Rendering rules

- Map rich text nodes to semantic HTML; never render raw HTML from the CMS without sanitising (allow-list).
- Headings in body start at H2 (page H1 is the title).
- Links: external get `rel="noopener"`; editors choose "open in new tab" sparingly.
- Embeds: allow-list (video providers), lazy-load behind a click-to-load facade to protect performance and privacy.
