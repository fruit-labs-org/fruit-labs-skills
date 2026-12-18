# House style (proven on client ad and launch work)

The senior reviewer's rule set, as it was given on real ad frames: **simple, elegant, Apple-like, right-aligned thin titles, one idea per frame.**

## Values at 1080 px wide
| Element | Value |
|---|---|
| Outer margin | 80–100 px |
| Headline | 80–110 px, weight 200–300, line-height 1.0–1.05, letter-spacing −0.01 to −0.02 em, right-aligned |
| Support line | 30–38 px, weight 300–400, opacity 0.7–0.8 |
| CTA | 28–34 px, weight 400–500, with an accent arrow or underline |
| Colours | near-black (#0d0d10 to #1d1d1f) or off-white (#f5f5f7) base, 1 accent used once |
| Background | quiet radial or linear gradient, or a soft studio photo; no patterns behind text |
| Product | one hero, large, with a soft shadow, placed opposite the title |

## Do / don't
- Do keep 40–60 % of the frame empty.
- Do align the title and CTA on the same right edge.
- Do repeat the same layout across a set so the feed looks curated.
- Don't use more than one typeface, outlines on text, drop shadows on text, or stock-icon clutter.
- Don't stack badges ("NEW", "-20 %", "BEST") on top of the hero.
- Don't centre everything by default. Centre only symmetric hero shots or end cards.

## Batch from a content CSV
1. `content.csv`: `id,headline,support,cta,image`.
2. A short Python script reads the CSV, HTML-escapes each value, fills tokens in `post.template.html` (`{{headline}}`...), and writes `build/<id>.html`. Use `<br>` only from an explicit `|` in the CSV for controlled line breaks.
3. `render_html.sh build/<id>.html out/<id>.png 1080 1350 1` for each row.
4. Build a contact sheet (ImageMagick `montage` or a small HTML grid rendered by Chrome) and review it as a set.

## Typography details that read as "premium"
- Use real typographic quotes and apostrophes (’ “ ”), an en dash for ranges, and a thin space before units if the brand uses it.
- Balance multi-line headlines (`text-wrap: balance`) or break them by hand for meaning ("Quiet / power.").
- Thin weights need size: under ~48 px at 1080 wide, step up to 300–400.
