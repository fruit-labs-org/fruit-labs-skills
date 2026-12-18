# Card specs

## Sizes (trim; confirm with the printer's template)
| Region | mm | Page with 3 mm bleed |
|---|---|---|
| Much of Europe | 85 × 55 | 91 × 61 |
| US / Canada | 88.9 × 50.8 (3.5 × 2 in) | 95.25 × 57.15 with 1/8 in bleed |
| Australia, India (common), others | 90 × 55 (India also 89 × 51 / 3.5 × 2 in) | 96 × 61 |
| Japan | 91 × 55 | 97 × 61 |
| Card-wallet (ISO/IEC 7810 ID-1) | 85.6 × 53.98 | 91.6 × 59.98 |

## Paper and finish (ask the printer what they stock)
- 300–450 gsm. Matte or soft-touch laminate looks premium and takes pen poorly. Uncoated takes pen well and makes colour duller.
- **Spot UV:** a separate mask, 100 % spot named as the printer asks; avoid tiny text (< 8 pt) and hairlines.
- **Foil (hot or digital):** separate mask; lines and gaps ≥ 0.3 mm (printer-specific); avoid large solid foil areas next to fine detail.
- **Letterpress / emboss:** separate plate files; strokes ≥ 0.3–0.5 mm; no detail in the bleed.
- **Rounded corners** (typically 3–6 mm radius): keep art away from the corners; still supply square-cornered art with bleed.
- **Edge painting / duplex boards:** the printer's template rules.

## QR code
- Content: a vCard (`BEGIN:VCARD...`), a short stable URL, or a booking link. Error correction M (15 %) or Q if a logo sits in the middle.
- Size ≥ 15 mm for a short URL, larger for vCards (more modules), plus a quiet zone of 4 modules. Dark on light, never inverted.
- Test on 2 phones (iOS and Android camera apps) from a print, not only from the screen.

## Team batch outline
1. `people.csv` with columns `name,role,phone,email` (UTF-8; check accents and non-Latin scripts render in the chosen font).
2. A Python script reads the CSV, replaces `{{name}}`-style tokens in `card.template.html`, HTML-escapes the values, and writes `out/<slug>.html`.
3. Render each one with `render_html.sh`, then `preflight_image.py out/*.pdf --size-mm 91x61`.
4. Make a contact sheet PNG of all fronts for proofreading. A human signs it off before the order.
- Long names: let the template shrink the name size by 0.5 pt steps to a floor (e.g. 9 pt), or break onto 2 lines. Never let it overflow silently. Check each render.

## Content checklist
- Name exactly as the person wants it (accents, order).
- Role (short), phone with the country code, email, website, address only if visitors come.
- Social handles only if they're active and used for business.
- Back side: logo, tagline or a single message; or a useful extra (map, QR).
