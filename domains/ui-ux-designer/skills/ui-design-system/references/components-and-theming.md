# Components and theming

## Token naming
`<layer>.<category>.<role>.<variant>.<state>`. Examples: `theme.light.action.primary.bg`, `theme.dark.text.muted`, `space.4`.
- Name by **role**, not by look: `text.danger`, never `text.red`.
- Keep the semantic layer small: about 12–20 colour roles per theme. If a role is used once, it's a component token.
- CSS variable = token path minus layer and theme: `theme.light.action.primary.bg` → `--action-primary-bg`.

## Theming CSS
```css
:root, [data-theme="light"] { color-scheme: light; --surface-base: #ffffff; --text-default: #0f172a; /* … */ }
[data-theme="dark"]        { color-scheme: dark;  --surface-base: #020617; --text-default: #f8fafc; /* … */ }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme]) { color-scheme: dark; --surface-base: #020617; /* … */ }
}
```
No-flash theme script, inline in `<head>` before CSS paints:
```html
<script>
  try { var t = localStorage.getItem('theme'); if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; } catch (e) {}
</script>
```
- `color-scheme` makes native controls, scrollbars and form fields match.
- Images/illustrations: provide dark variants or reduce brightness of photos slightly; never invert logos automatically.
- Shadows hardly read on dark surfaces; use a lighter "raised" surface plus a subtle border instead.

## Dark theme rules of thumb
- Surfaces: near-black (L ≈ 4–10%), not `#000`. Raised surfaces get lighter, not darker.
- Brand colour: step 1–2 lighter than in light mode (e.g. 600 → 400), and put dark text on it if white fails 4.5:1.
- Status colours: lighter steps (danger 400) for text; re-run contrast per theme.
- Text: off-white (`#f8fafc`-ish) reduces halation compared with pure white.

## Component spec template (one per component)
```
Name / purpose (one line) / when NOT to use it
Anatomy: parts with token names
Variants: primary | secondary | ghost | danger
Sizes: sm 32px | md 40px (default) | lg 48px
States: default, hover, focus-visible, active, disabled, loading, error, empty, selected
Keyboard: Tab focus; Enter/Space activate; Esc closes (overlays); arrows inside composites
ARIA: native element first; list any aria-* used and why
Content rules: label length, sentence case, no trailing period on buttons
Do / Don't: 2 each, with screenshots
Tokens used: list
```

## Native element first
| Need | Use | Avoid |
|---|---|---|
| Action | `<button type="button">` | `<div onClick>` |
| Navigation | `<a href>` | button that routes |
| Modal | `<dialog>` + `showModal()` (focus trap, Esc, inert background built in) | hand-rolled overlay |
| Toggle | `<input type="checkbox" role="switch">` or `<button aria-pressed>` | div with click handler |
| Select | native `<select>` unless you need search/multi | custom listbox without full ARIA pattern |
| Disclosure | `<details><summary>` | custom accordion for simple cases |

For composite widgets (tabs, combobox, menu, tree) follow the WAI-ARIA Authoring Practices pattern exactly: roles, keyboard map, focus management.

## States that juniors forget
- **disabled vs aria-disabled**: `disabled` removes from tab order and tooltips can't explain why. For "why can't I click this?" cases use `aria-disabled="true"` + prevent action + visible reason.
- **Loading** button: keep width fixed (no layout shift), keep label for screen readers, set `aria-busy="true"` on the region being updated.
- **Error**: text message linked with `aria-describedby`, not colour only; `aria-invalid="true"` on the field.
- **Empty**: every list/table has an empty state with a next action.
- **Long content**: 3× longer labels (translations), RTL mirroring with logical properties (`margin-inline-start`).

## Sizing
- Controls: 32 / 40 / 48 px heights; default 40. WCAG floor is 24×24 CSS px (SC 2.5.8); Apple HIG recommends 44×44 pt and Material 48×48 dp for touch.
- Icon buttons: visual icon 16–20 px inside a ≥ 32 px hit area; give `aria-label`.
- Spacing on a 4 px base; layout gaps from 8 px upward.
