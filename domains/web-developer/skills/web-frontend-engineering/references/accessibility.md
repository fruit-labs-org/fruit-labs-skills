# Accessibility: WCAG 2.2 AA working checklist

WCAG 2.2 became a W3C Recommendation on 5 Oct 2023. It adds 9 criteria to 2.1 and removes 4.1.1 Parsing. AA conformance = all Level A + AA criteria.

## New in 2.2 (A/AA ones you must meet)
| SC | Level | Test |
|---|---|---|
| 2.4.11 Focus Not Obscured (Minimum) | AA | Tab through with sticky header/footer/cookie bar open: focused element never fully hidden |
| 2.5.7 Dragging Movements | AA | Every drag (sortable list, slider, map) has a single-pointer alternative (buttons, click-to-move) |
| 2.5.8 Target Size (Minimum) | AA | Targets ≥ 24×24 CSS px, or enough spacing (24 px circle doesn't overlap another target); inline links exempt |
| 3.2.6 Consistent Help | A | Help/contact link in same relative place on every page that has it |
| 3.3.7 Redundant Entry | A | Data entered earlier in a flow is auto-filled or selectable (e.g. "billing same as shipping") |
| 3.3.8 Accessible Authentication (Minimum) | AA | No memorize/transcribe/puzzle step without alternative; paste and password managers allowed |
(AAA: 2.4.12, 2.4.13 Focus Appearance, 3.3.9.)

## Core checks that catch most failures
- **Names**: every control has an accessible name (`<label>`, `aria-label` for icon buttons). Run axe.
- **Keyboard (2.1.1, 2.1.2, 2.4.3)**: Tab order logical; Esc closes dialogs; focus returns to trigger; no trap.
- **Focus visible (2.4.7)**: `:focus-visible { outline: 2px solid; outline-offset: 2px }` with 3:1 contrast against adjacent colours.
- **Contrast**: 1.4.3 text 4.5:1 (large ≥ 24 px or 18.66 px bold: 3:1); 1.4.11 UI components and graphics 3:1.
- **Structure (1.3.1, 2.4.6)**: one `h1`, headings in order, landmarks (`header`, `nav`, `main`, `footer`), lists as lists, tables with `th` + `scope`.
- **Forms (3.3.1, 3.3.2, 1.3.5)**: visible labels, `autocomplete` tokens (`email`, `name`, `street-address`...), errors as text next to field and in a summary, `aria-invalid`, `aria-describedby`.
- **Reflow (1.4.10)**: 320 CSS px wide, no 2-D scroll (except tables/maps). **Resize (1.4.4)**: 200 % zoom.
- **Text spacing (1.4.12)**: no clipping when line-height 1.5, letter 0.12em, word 0.16em.
- **Status messages (4.1.3)**: toasts/spinners/results counts announced via `role="status"` / `aria-live="polite"`.
- **Motion (2.3.3 AAA but expected)**: honour `prefers-reduced-motion`. **2.2.2**: pause for auto-moving content > 5 s.
- **Media (1.2.x)**: captions on video, transcripts on audio.
- **Language (3.1.1)**: `<html lang="en">`.

## Component patterns (follow WAI-ARIA APG)
- Dialog: native `<dialog>` with `showModal()` or a library; focus first meaningful control; `aria-labelledby`; inert background.
- Menu button / disclosure: prefer disclosure (`aria-expanded` on a button) for site nav; true `menu` role only for app menus.
- Combobox, tabs, listbox, slider: use React Aria or Radix primitives rather than hand-rolling.
- Spinner: `<span role="status"><svg aria-hidden="true" .../><span class="sr-only">Loading…</span></span>`; on buttons, keep the label and set `aria-busy="true"`, disable double-submit.

## Manual pass (15 min per flow)
1. Keyboard only. 2. VoiceOver (macOS/iOS) or NVDA (Windows): headings list, landmarks, form labels, error announcement. 3. 200 % zoom + 320 px. 4. Windows High Contrast / forced-colors: focus and icons still visible.

## Law context (not legal advice)
- EU European Accessibility Act applies from 28 June 2025 to many consumer services; EN 301 549 maps to WCAG AA.
- US: ADA Title II rule for state/local government web content references WCAG 2.1 AA. Get legal review for compliance claims.
