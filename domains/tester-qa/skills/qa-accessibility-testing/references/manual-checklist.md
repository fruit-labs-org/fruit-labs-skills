# WCAG 2.2 AA manual checklist (per page or state)

Mark each: Pass / Fail / N/A, with a note. SC numbers from WCAG 2.2 (W3C, 12 Dec 2024). 4.1.1 Parsing is obsolete in 2.2 and not tested.

## Structure and semantics
- [ ] 2.4.2 Page titled: unique, descriptive `<title>`
- [ ] 3.1.1 Language of page set (`<html lang>`); 3.1.2 changes of language marked
- [ ] 1.3.1 Headings form a logical outline (one h1, no skipped levels used for styling); lists, tables, landmarks are real HTML
- [ ] 2.4.1 Bypass blocks: skip link or landmarks
- [ ] 2.4.6 Headings and labels describe topic/purpose
- [ ] 1.3.2 Reading order in the DOM matches visual meaning
- [ ] 1.3.5 Identify input purpose: `autocomplete` on personal-data fields (name, email, tel, address)

## Keyboard and focus
- [ ] 2.1.1 Everything works by keyboard (menus, modals, carousels, date pickers, custom selects)
- [ ] 2.1.2 No keyboard trap (can Tab out of every widget; Esc closes dialogs)
- [ ] 2.1.4 Single-character shortcuts can be turned off or remapped
- [ ] 2.4.3 Focus order logical; focus moves into opened dialogs and returns to the trigger on close
- [ ] 2.4.7 Focus visible on every interactive element
- [ ] 2.4.11 Focus not obscured (minimum): focused element is not entirely hidden by sticky header/footer, chat widget, cookie banner
- [ ] 3.2.1 / 3.2.2 Focus or input doesn't trigger unexpected context change (no auto-submit on select)

## Pointer and touch
- [ ] 2.5.1 Multipoint/path gestures have single-pointer alternatives
- [ ] 2.5.2 Actions fire on up-event or can be aborted
- [ ] 2.5.3 Label in name: visible label text is in the accessible name
- [ ] 2.5.4 Motion actuation has a UI alternative
- [ ] 2.5.7 Dragging movements have a single-pointer alternative (e.g. buttons to reorder)
- [ ] 2.5.8 Target size ≥ 24×24 CSS px, or spacing exception, or inline/equivalent/UA/essential exception

## Visual
- [ ] 1.4.1 Colour is not the only way to convey information (errors, links in text, charts)
- [ ] 1.4.3 Text contrast ≥ 4.5:1; large text ≥ 3:1 (large = 18 pt / 24 px, or 14 pt / 18.66 px bold)
- [ ] 1.4.11 Non-text contrast ≥ 3:1: input borders, icons that convey meaning, focus indicators, chart parts
- [ ] 1.4.4 Resize text to 200%: no loss of content/function
- [ ] 1.4.10 Reflow at 320 CSS px width: no two-dimensional scrolling (except maps, tables, toolbars where essential)
- [ ] 1.4.12 Text spacing override doesn't clip/overlap text
- [ ] 1.4.13 Content on hover/focus (tooltips) is dismissible (Esc), hoverable, persistent
- [ ] 1.3.4 Orientation not locked
- [ ] 1.4.5 No images of text (except logos)

## Forms and errors
- [ ] 1.3.1 / 4.1.2 / 3.3.2 Every field has a programmatic label; required fields indicated in text, not only colour or asterisk without explanation
- [ ] 3.3.1 Errors identified in text and associated with the field (`aria-describedby`, `aria-invalid`)
- [ ] 3.3.3 Error suggestions given ("Enter a date like 31/12/2026")
- [ ] 3.3.4 Legal/financial/data submissions are reversible, checked or confirmed
- [ ] 4.1.3 Status messages (added to cart, saved, n results) announced without focus change (`role="status"`/`alert`)
- [ ] 3.3.7 Redundant entry: info already given is prefilled or selectable
- [ ] 3.3.8 Accessible authentication (minimum): no cognitive function test without alternative/mechanism; paste and password managers allowed; object recognition and personal content exceptions noted
- [ ] 3.2.6 Consistent help: help/contact mechanisms in the same relative order on every page

## Media and time
- [ ] 1.1.1 Meaningful images have accurate alt; decorative images `alt=""`
- [ ] 1.2.1–1.2.5 Captions, transcripts, audio description as applicable
- [ ] 1.4.2 Auto-playing audio > 3 s can be paused/stopped/volume-controlled
- [ ] 2.2.1 Time limits adjustable/extendable; 2.2.2 moving/auto-updating content can be paused
- [ ] 2.3.1 Nothing flashes more than 3 times per second

## Navigation and consistency
- [ ] 2.4.4 Link purpose clear from link text (+ context); no "click here" lists
- [ ] 2.4.5 Multiple ways to find pages (nav + search or sitemap)
- [ ] 3.2.3 / 3.2.4 Consistent navigation and identification across pages
- [ ] 4.1.2 Custom widgets expose name, role, state (expanded, selected, checked)
