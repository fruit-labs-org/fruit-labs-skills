# WCAG 2.2 AA for components

WCAG 2.2 became a W3C Recommendation in October 2023; the current edition is dated 12 December 2024. It adds 9 success criteria and removes 4.1.1 Parsing.

## New in 2.2 (levels A and AA are what "AA conformance" requires)
| SC | Name | Level | What it means for components |
|---|---|---|---|
| 2.4.11 | Focus Not Obscured (Minimum) | AA | A focused component is not *entirely* hidden by author content (sticky header/footer, cookie bar, chat bubble). Fix: `scroll-padding-top/bottom` = sticky height; make banners modal or non-overlapping. |
| 2.4.12 | Focus Not Obscured (Enhanced) | AAA | No part hidden. Nice to have. |
| 2.4.13 | Focus Appearance | AAA | Indicator area and contrast minimums. Aim for 2 px solid outline at ≥ 3:1 anyway. |
| 2.5.7 | Dragging Movements | AA | Anything done by dragging (slider, sortable list, resizer, map pan) can be done with single pointer without drag: +/- buttons, "move up/down", click-to-place. |
| 2.5.8 | Target Size (Minimum) | AA | Pointer targets ≥ 24×24 CSS px, unless spaced so a 24 px circle centred on each doesn't overlap another target/circle; or an equivalent control exists; or inline in text; or user-agent default; or essential. |
| 3.2.6 | Consistent Help | A | Help mechanisms (contact, chat, FAQ link) repeated across pages stay in the same relative order. |
| 3.3.7 | Redundant Entry | A | Don't make users re-type info already given in the same process: autofill it or let them select it ("Same as shipping address"). |
| 3.3.8 | Accessible Authentication (Minimum) | AA | No cognitive function test (remember password, puzzle) at any step, unless an alternative exists, a mechanism helps (password managers/paste allowed), or it's object/personal-content recognition. Never block paste in password or code fields. |
| 3.3.9 | Accessible Authentication (Enhanced) | AAA | No object/personal-content recognition exceptions. |

## Core AA checks every component must pass
- **1.4.3 Contrast:** text 4.5:1; large text (≥ 24 px, or ≥ 18.66 px bold) 3:1.
- **1.4.11 Non-text Contrast:** control boundaries, icons that convey meaning, focus indicators, chart parts: 3:1 vs adjacent colours.
- **1.4.1 Use of Color:** errors, links in text, selected states also shown by text, icon, underline or shape.
- **1.4.4 / 1.4.10 / 1.4.12:** 200% zoom, reflow at 320 CSS px wide without horizontal scroll, text spacing overrides don't clip.
- **2.1.1 Keyboard / 2.1.2 No Keyboard Trap:** everything works by keyboard; modals trap focus by design but release on close.
- **2.4.3 Focus Order / 2.4.7 Focus Visible.**
- **3.3.1 Error Identification / 3.3.2 Labels or Instructions.**
- **4.1.2 Name, Role, Value:** every control has an accessible name and correct role/state.
- **4.1.3 Status Messages:** toasts, "saved", result counts, loading use `role="status"` / `role="alert"`.
- **2.2.2 Pause, Stop, Hide:** auto-moving content > 5 s (carousels) can be paused.
- **2.3.3 Animation from Interactions** is AAA, but honour `prefers-reduced-motion` anyway; it's cheap.

## Per-component quick list
- **Button:** native `<button>`, name, ≥ 24 px target (house 40), focus ring 3:1, loading keeps name.
- **Input:** visible `<label for>`, border 3:1, error text via `aria-describedby`, `autocomplete` tokens (helps 3.3.7 and 1.3.5).
- **Checkbox/Switch:** whole label clickable, state not colour-only.
- **Dialog:** `<dialog>` with `showModal()`, labelled by its heading, focus returns to trigger.
- **Toast:** `role="status"` (or `alert` for errors), stays ≥ 5 s or until dismissed, doesn't cover focused element.
- **Tooltip:** shows on hover and focus, dismissible with Esc, hoverable (1.4.13), never the only place for essential info.
- **Tabs:** WAI-ARIA tabs pattern, arrow keys move between tabs.
- **Slider/sortable:** non-drag alternative (2.5.7).
