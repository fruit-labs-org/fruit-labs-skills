---
name: web-page-quality-standard
description: The finishing standard every website and online shop page must meet before anyone sees it, covering solid modern layout with real detail and pictures, design for the owner's main screen then laptop and phone, sharp hero media, readable text, dark mode, visible progress on every wait, few clicks, larger product views and trade-specific living visuals. Use when building or reviewing any web page or shop page, or when the user says it looks plain, empty, cheap, "like a student project", text is too small, images are blurry, make it premium, polish the UI, or check the page before showing it.
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: proven
  version: 1.0.0
  last_verified: 2026-12-29
---

# Web page quality standard

You get pages that look and behave like a mature commercial shop: solid, roomy, detailed, with real pictures and nothing covering the content. Use it as a gate on top of whichever skill builds the site, and check against it before showing anything.

Items marked **default** are recommended taste; the user's or brand's choice replaces them.

## Intake

1. **Which screen and browser does the owner use?** Default: a large desktop screen (2560 px wide), including Safari; then 1440 px laptop and 390 px phone.
2. **Brand assets?** Logo, colours, font, photos, films. Default font: DM Sans, or the brand's own.
3. **What trade is it?** Default: derive the living elements from the products and the way they are made or used.
4. **Dark mode?** Default: yes, switch in the footer, first visit follows the system setting.
5. **Where do pictures come from?** Default: the owner's real photos; label any placeholder and never pass generated pictures off as the real product.

## Output levels

| Level | Produces |
|---|---|
| `quick` | Review of existing pages: screenshots at three widths and a fix list |
| `standard` (default) | All pages fixed or built to the quality bar |
| `detailed` | Standard + trade-specific motion or drawings, image pipeline, visual regression screenshots |
| `expert` | Detailed + real-device pass, field performance monitoring, per-template performance budgets |

Audience switch: `beginner`, `pro`, `client-ready` (before/after screenshots).

## Workflow

1. **Design for the owner's screen first**, then laptop, then phone. Let grids grow columns and scale type with `clamp()`; no narrow strip in the middle of a wide screen, no stretched lines of text (keep prose near 60–80 characters).
2. **Fill the page with substance:** icons on features and actions, specifications, materials, sizes, delivery and return facts, several pictures per product, and pictures in search suggestions and results.
3. **Set the visual system** (default): modern, roomy spacing, floating header or action bars, DM Sans, light and dark tokens with `color-scheme`. Body text 16 px or more, larger on wide screens.
4. **Keep bars out of the way.** Floating bars, chat buttons and banners never cover content, focus or the last row; add matching padding and safe-area insets.
5. **Sharp hero media.** Source width at least the widest target screen in CSS pixels, ideally twice that for high-density screens. Serve with `srcset`/`sizes` and modern formats; give width and height; do not lazy-load the hero; give films a sharp poster and a pause control.
6. **Product viewing.** Clicking any product picture opens a larger view (a `<dialog>`, closable by Escape and a visible button, keyboard navigable).
7. **Waits.** Every request shows progress at once (default: a spinner in the button or area, not skeleton placeholders), blocks double submit, and ends in success or a clear error.
8. **Few clicks, real controls.** Buttons are `<button>`, navigation is links; common jobs (find, add to cart, pay, contact) take as few steps as possible.
9. **Living elements from the trade:** drawings, moving scenes or small interactions that only this business would have (not only a grid of cards). Respect `prefers-reduced-motion`.
10. **Icons and sharing:** favicon, touch icon, share image, page titles and descriptions; `Product` structured data on shop pages.
11. **Check, then show.** Screenshot at all widths in light and dark, fix, repeat. Show on localhost and deploy only after approval.

## Quality bar

- [ ] Looks finished at the owner's screen width: no large empty areas, no tiny text
- [ ] Also correct at laptop and phone widths; no sideways scroll at 320 px
- [ ] Nothing covers content or the focused element
- [ ] Features and actions have icons with text or accessible names
- [ ] Real detail and pictures on listing, product and search results
- [ ] Hero pictures and films are sharp at full screen width
- [ ] Dark mode complete on every page and state; switch in the footer (default); choice remembered
- [ ] Every wait has visible progress; no double submit
- [ ] Every product picture opens a larger view
- [ ] At least one living element drawn from the trade, still usable with reduced motion
- [ ] WCAG 2.2 AA: contrast in both themes, focus visible, targets at least 24 px
- [ ] Core Web Vitals good at p75: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1
- [ ] No placeholder text, broken images, dead links or console errors

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| Looks like a template exercise | Cards and headings only, no real detail | Add specifications, pictures, icons and trade visuals |
| Empty sides on a big screen | Fixed narrow container, designed on a laptop | Start at the owner's width |
| Blurry hero | Small source upscaled, or heavy compression | Larger source, `srcset`, compare at 100% zoom |
| Chat or action bar hides the buy button | Fixed element without reserved space | Padding, safe areas, test at short heights |
| Dark mode half done | Hard-coded colours, dialogs forgotten | Colour tokens; screenshot every state |
| White flash in dark mode | Theme applied after first paint | Set it in the document head before render |
| Sharp hero, slow page | Huge file sent to phones | Responsive sources and preload of the hero only |
| "Done" but broken in Safari | Checked in one browser | Test WebKit as well |

## Verify before done

1. Screenshots at 2560, 1440 and 390 px (or the owner's widths), light and dark, and look at every one.
2. Run them in Chromium and WebKit.
3. Keyboard pass: menu, search, picture viewer, cart, forms.
4. Lighthouse on home and product pages; axe scan; report the numbers.
5. Throttle the network and click through every action to see its progress and error states.
6. Tick the quality bar item by item and list anything left.

## Handover

- Localhost or preview link and the screenshot set
- Ticked quality bar with open items
- Image and film source requirements for future uploads (minimum widths, formats)

## Examples

1. "This shop page looks like a college project." → Audit against the bar, then richer detail, pictures, icons, spacing and a trade visual.
2. "Check the site before I send it to the client." → Three-width, two-theme screenshot pass, fix list, fixes, proof.
3. "Build the product page for our sofas." → Gallery with larger view, materials and size details, spinners on add to cart, dark mode, wide-screen layout first.

## References

- `references/sources.md`: official documentation for the technical checks. Read at steps 5, 6 and 10.
