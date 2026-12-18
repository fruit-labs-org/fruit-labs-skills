# Field mapping document (template)

One mapping doc per target entity. Keep it in the repo next to the transform script; the script must implement exactly what this says.

## Header
- Entity: `<products | posts | customers | ...>`
- Source: `<file/table/API>`, export date, row count, profile file
- Target: `<platform/table>`, environment (staging/prod)
- Owner who signs off: `<role>`; sign-off date
- Natural key in source: `<sku>`; key in target: `<handle / slug / id>`; legacy ID stored in: `<field>`

## Field table
| # | Target field | Type / limits | Required | Source field(s) | Transform rule | Default if blank | Validation | Example in → out |
|---|---|---|---|---|---|---|---|---|
| 1 | title | text ≤ 255 | yes | `Name` | trim, collapse spaces | — (reject row) | not blank | `"  Steel  Bottle "` → `Steel Bottle` |
| 2 | handle/slug | lowercase-hyphen | yes | `Name` or `old_url` | slugify; keep old slug if URL must stay | — | unique | `/shop/steel-bottle` → `steel-bottle` |
| 3 | price | decimal(12,2) | yes | `Price` | strip currency + thousands separator, Decimal | — (reject) | ≥ 0 | `"1,029.00"` → `1029.00` |
| 4 | published_at | timestamptz / ISO 8601 | no | `Date` | parse as DD/MM/YYYY (confirmed with owner), source time zone `<tz>` | null | not in future | `03/04/2025` → `2025-04-03T00:00:00+00:00` |
| 5 | category | reference | no | `Category` | via lookup table below | `Uncategorised` | target exists | `Kitchenware` → `kitchen` |
| 6 | legacy_id | text | yes | `ID` | copy | — | unique | `1042` → `1042` |

## Not migrated (must be explicit)
| Source field | Why not | Who agreed |
|---|---|---|
| `internal_notes` | contains personal data, not needed | owner |

## Lookup tables
Every enum/category/status gets a full value-to-value table, including "unknown → ?". Unmapped values go to `exceptions.csv`, never silently to a default.

| Source value | Target value |
|---|---|
| Kitchenware | kitchen |

## ID crosswalk (output of the load, kept permanently)
`legacy_id, new_id, entity, old_url, new_url, loaded_at`
Used for: relationships in later loads, redirects, support lookups, delta syncs.

## Decisions to record
- Date formats and time zone of the source (ask; never guess from a sample of days ≤ 12).
- Rich text: HTML allowed? Which tags stripped? Embedded images re-hosted?
- Media: re-upload vs link; file naming; alt text source.
- Duplicates: which record survives (see `data-cleanup-dedup`).
- Character set: everything UTF-8; check for mojibake (`Ã©`, `â€™`) in the profile.
