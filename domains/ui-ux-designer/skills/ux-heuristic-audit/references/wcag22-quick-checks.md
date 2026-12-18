# WCAG 2.2 AA quick checks (about 20 minutes per flow)

Not a conformance audit. It catches the most common blockers. Report it as "quick checks".

## Manual (do these first)
| # | Check | How | SC |
|---|---|---|---|
| 1 | Keyboard only | Unplug the mouse. Tab/Shift+Tab/Enter/Space/Esc/arrows through the whole task | 2.1.1, 2.1.2 |
| 2 | Focus visible | Every focused element has a clear indicator | 2.4.7 |
| 3 | Focus not obscured | Tab near sticky headers, footers, cookie bars, chat bubbles: focused item never fully hidden | 2.4.11 (new) |
| 4 | Focus order | Order matches visual/logical order; modal traps focus and returns it on close | 2.4.3 |
| 5 | Contrast | Spot-check body, muted, placeholder, button text (4.5:1; large 3:1) and input borders/icons/focus ring (3:1) | 1.4.3, 1.4.11 |
| 6 | Colour alone | Errors, required fields, links in text, chart series have a non-colour cue | 1.4.1 |
| 7 | Target size | Small icon buttons/links ≥ 24×24 CSS px or enough spacing | 2.5.8 (new) |
| 8 | Dragging | Sliders, reorder, kanban, maps have a non-drag alternative | 2.5.7 (new) |
| 9 | Zoom & reflow | 200% zoom: no loss of content; 320 CSS px width: no horizontal scroll for text | 1.4.4, 1.4.10 |
| 10 | Forms | Visible labels, instructions, specific errors linked to fields, `autocomplete` on personal fields | 3.3.1, 3.3.2, 1.3.5 |
| 11 | Redundant entry | Nothing asked twice in the same process without autofill/select | 3.3.7 (new) |
| 12 | Authentication | Paste allowed in password/OTP fields; password managers work; no puzzle CAPTCHA without an alternative | 3.3.8 (new) |
| 13 | Consistent help | Help/contact links in the same relative place on each page | 3.2.6 (new) |
| 14 | Images | Informative images have meaningful alt; decorative `alt=""` | 1.1.1 |
| 15 | Headings & landmarks | One `h1`, logical levels, `main`/`nav` present | 1.3.1, 2.4.6 |
| 16 | Page title | Unique, descriptive `<title>` per page/step | 2.4.2 |
| 17 | Status messages | Toasts, "saved", result counts announced (`role="status"`) | 4.1.3 |
| 18 | Motion | Auto-playing/moving content > 5 s can be paused; `prefers-reduced-motion` respected | 2.2.2 |
| 19 | Media | Captions on video with speech; transcript for audio | 1.2.2 |
| 20 | Screen reader smoke test | VoiceOver (macOS/iOS) or NVDA (Windows): complete the core task once | 4.1.2 |

## Automated (axe)
- Browser: axe DevTools extension on each key page and state (open modals/menus first).
- Scripted, if the project has Playwright:
```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('checkout a11y', async ({ page }) => {
  await page.goto('/checkout');
  const results = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  console.log(results.violations.map(v => `${v.id} (${v.impact}): ${v.nodes.length}`).join('\n'));
  expect(results.violations).toEqual([]);
});
```
- Report: tool + version, pages/states scanned, rule ID, impact, node count, example selector.
- State clearly that automated tools cover only part of WCAG; the manual table above is required.

## Contrast tooling
- Browser DevTools colour picker shows contrast ratio.
- For token pairs, `ui-design-system/scripts/contrast_check.py --pair "#6b7280" "#ffffff"` (WCAG formula, exit 1 on fail).
