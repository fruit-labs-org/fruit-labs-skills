---
name: social-media-graphics
description: Designs social media posts, carousels, stories and ad creatives that look premium and stay inside each platform's crop and safe zones. It covers Instagram (4:5 feed, 3:4 grid, 9:16 stories and reels covers), Facebook, LinkedIn, X, YouTube thumbnails and Pinterest, built as HTML/CSS templates rendered to exact-size PNGs by headless Chrome, or in Figma or Canva. Use it when the user asks for an "Instagram post", "story", "carousel", "social media creative", "ad creative", "post design", "thumbnail", "festival post", "launch post" or "a set of posts for this week".
license: MIT
metadata:
  author: Fruit Labs
  domain: graphic-designer
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Social posts, stories and ad creatives

Scroll-stopping, on-brand graphics at the exact pixel size for each placement, with text kept out of UI overlays and grid crops. The proven house style: **simple, elegant, Apple-like, one idea per frame, thin right-aligned titles, generous space**. The proven method: HTML/CSS templates rendered with headless Chrome, so a whole week of posts comes from one template and a content file, and every frame shows real fonts and real copy in the preview.

## Intake

1. **Platforms and placements?** Default: Instagram feed 4:5 (1080×1350) + story 9:16 (1080×1920). Add others on request (sizes in `references/platform-specs.md`).
2. **One idea per frame:** what's the single message and the action? Default: derive it from the brief; one headline ≤ 6 words, one support line, one CTA.
3. **Brand kit:** logo, colours, fonts (files), photo style? Default: ask; if missing, a neutral premium kit (near-black, off-white, one accent; one sans in light and regular).
4. **Organic or paid?** Paid ads follow the stricter ad safe zones and ad policies. Default: organic.
5. **How many, and as a carousel?** Default: 1 post + 1 story; carousels 5–7 frames with one continuous story.
6. **Assets:** product photos or cut-outs, approval to use any people's photos. Default: product cut-outs on clean gradients.

## Output levels

- **quick:** 1 frame PNG at 1×.
- **standard (default):** post + story versions, a contact sheet, captions and alt text.
- **detailed:** adds a carousel or week set from one template plus a content CSV, safe-zone overlays, and 2 headline variants for testing.
- **expert:** adds ad-placement variants (feed, stories, reels covers), an A/B plan, a motion version (CSS or video export), and an accessibility pass (contrast, alt text, no text-only images).
- **Audience:** `beginner` explains safe zones in one line; `pro` lists specs; `client-ready` gives the frames, captions and posting notes only.

## Workflow

1. **Write the copy first** in `copy.md`: headline (≤ 6 words), support line (≤ 10 words), CTA (2–3 words), caption, hashtags (3–5 relevant), alt text. Approve it before design.
2. **Start from `examples/post.html`** (1080×1350, thin right-aligned title, product left-low, CTA right-low). Change the size via `--w`/`--h` for other placements. Load fonts from local files.
3. **Compose to the house style:**
   - one focal object, one headline
   - title weight 200–300, right-aligned, ragged left
   - 80–100 px outer margins at 1080 wide
   - max 2 type sizes plus the CTA
   - accent colour used once
   - dark or quiet gradient backgrounds, no busy patterns behind text
4. **Respect the safe zones** (`references/platform-specs.md`):
   - 4:5 feed posts: the profile grid shows a centred 3:4 crop (~1012 px wide), so keep key content there (`post.html#safe` shows it).
   - Stories/reels: keep text clear of the top ~14 % and bottom ~35 % for ads (Meta's guidance); 250 px top/bottom for organic.
5. **Render:** `../graphic-design-render-toolchain/scripts/render_html.sh post.html out/post-1.png 1080 1350 1`. Batch: loop over a content CSV, write one HTML per row, render each.
6. **Contact sheet and self-review:** put all frames side by side and check consistency, one idea per frame, spelling and contrast. Revise before showing.
7. **Show locally** (PNG previews with captions) and get approval. Never post, schedule or upload from the user's accounts without explicit permission.
8. **Export:** PNG for graphics with text (sharper), JPEG quality 85–92 for photo-heavy frames. sRGB, exact pixels, no transparency.

## Quality bar

- [ ] Exact pixel size per placement (`preflight_image.py --px 1080x1350`).
- [ ] One idea per frame: one headline, one visual, one CTA.
- [ ] Headline readable on a phone at arm's length: ≥ 60 px at 1080 wide for feed, ≥ 70 px for stories.
- [ ] Text contrast ≥ 4.5:1 (≥ 3:1 for ≥ 24 px light text on solid backgrounds) per WCAG 2.2.
- [ ] Nothing important in the grid-crop edges or the story UI zones.
- [ ] Real fonts and real copy in every preview; no lorem ipsum.
- [ ] Alt text written for each image; no information only in the image.
- [ ] Logo used small and consistent (same corner, same size) or not at all; the product is the hero.
- [ ] Claims checked against the source (prices, offers, specs, dates); paid ads checked against the platform's ad policies.

## Common mistakes

- **Too many messages per frame.** Headline, 4 bullets, offer, logo and 3 badges means nobody reads any of it. Fix: split into a carousel, one idea each.
- **Big centred bold titles everywhere.** It looks loud and cheap. Fix: the house style, with a thin weight, right-aligned and lots of space (the senior reviewer's standing note).
- **Text under the story UI** (profile bar, reply box, CTA sticker). Fix: the safe-zone overlay before export.
- **4:5 posts cropped on the profile grid.** The side edges get cut. Fix: keep content inside the centred 3:4 area.
- **Exporting at 2× "for quality".** Platforms recompress it to their size anyway, and text can come out softer. Fix: export at the target size. Keep a 2× master only for reuse.
- **System fonts in renders.** They differ between machines, and the client sees a different font from the one they approved. Fix: local `@font-face` files.
- **Screenshot-quality product images.** Fix: use originals or cut-outs (`product-photo-editing`).

## Verify before done

```bash
python3 ../graphic-design-render-toolchain/scripts/preflight_image.py out/*.png --px 1080x1350
```
- Open the contact sheet and every frame at 100 %. Check against `copy.md` word by word.
- Overlay the safe-zone view for stories.
- Check contrast of the headline against its background (use a contrast checker on the two colours).

## Handover

`out/` PNG/JPG per placement named `<date>-<campaign>-<n>-<w>x<h>.png`, `contact-sheet.png`, `copy.md` (captions, hashtags, alt text), the source HTML template, fonts, content CSV, and posting notes (best placement, first comment, link-in-bio).

## Examples

- "Make an Instagram post and story for our new wireless earbuds launch, premium feel." → A 1080×1350 and a 1080×1920 frame in the house style, caption and alt text, a contact sheet.
- "Create a 6-slide carousel explaining our 3-step onboarding." → 6 frames from one template, one idea per slide, a cover slide hook, an end-slide CTA.
- "Diwali greeting post for our clinic, elegant not loud." → A minimal festive post with tasteful motif, safe zones respected, and copy checked.
- "Design 3 ad variants for Meta stories to test headlines." → 3 frames that differ only in headline, ad safe zones applied, and an A/B note.

## References

- `references/platform-specs.md`: sizes, safe zones and file rules per platform, plus carousel rules. Read it at intake and step 4.
- `references/house-style.md`: the proven visual rules with CSS values, and the batch-from-CSV recipe. Read it at steps 2–5.
- `references/sources.md`
