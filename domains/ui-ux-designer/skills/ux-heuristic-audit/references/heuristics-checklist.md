# Nielsen's 10 usability heuristics: check questions

Names as published by NN/g (last updated 30 Jan 2024).

## 1. Visibility of system status
- Does every action give feedback within ~100 ms (pressed state) and show progress for waits > ~1 s?
- Is the current location clear (active nav, page title, step "2 of 4")?
- Are saves, uploads and background jobs confirmed?
- Loading: consistent pattern (house convention: spinner after ~300 ms delay, `role="status"`).
Typical fix: pressed/disabled states, progress indicators, toasts on success, step indicators.

## 2. Match between the system and the real world
- Words are the users' words, not internal or technical jargon ("Error 0x80" / "SKU" / "Entity").
- Icons and metaphors are familiar; order follows the real-world task order.
- Dates, currency, units in the user's locale.
Typical fix: rename using research/support-ticket vocabulary; reorder steps.

## 3. User control and freedom
- Can users undo, go back, cancel, close, edit after submit?
- Is there an exit from every modal, wizard and flow without losing data?
- Destructive actions: undo (better) or confirm (acceptable).
Typical fix: undo toast, "Back" preserving input, draft autosave.

## 4. Consistency and standards
- Internal: same component, same label, same position for the same action everywhere.
- External: platform conventions (logo → home, underlined links, standard icons, HIG/Material patterns).
Typical fix: design system components and tokens; content style guide.

## 5. Error prevention
- Constraints prevent errors (date pickers, input masks, disabled invalid options with a reason).
- Good defaults; confirmation for high-cost actions; warnings before data loss.
Typical fix: inline validation on blur, smart defaults, "unsaved changes" guard.

## 6. Recognition rather than recall
- Options visible instead of remembered; recent items, autocomplete, examples in fields.
- Info from step 1 shown again at step 3 when needed (also WCAG 3.3.7).
Typical fix: show context, previews, recently used, persistent labels (not placeholders).

## 7. Flexibility and efficiency of use
- Shortcuts for experts (keyboard shortcuts, bulk actions, saved filters) without hurting novices.
- Personalisation where it saves real time.
Typical fix: bulk edit, keyboard shortcuts with a help sheet, defaults remembered.

## 8. Aesthetic and minimalist design
- Every element earns its place; one primary action per view; clear visual hierarchy.
- No competing calls to action; no decoration that hides content.
Typical fix: remove/demote secondary content, tighten copy, spacing and type scale.

## 9. Help users recognize, diagnose, and recover from errors
- Error messages in plain language, say what happened, and how to fix it; placed next to the problem.
- Never only colour; never only a code; input preserved.
Typical fix: "Card number has 15 digits; it needs 16" next to the field; keep typed data.

## 10. Help and documentation
- Help is findable in context (tooltips, inline hints, empty states that teach) and searchable.
- Help/contact in a consistent place across pages (WCAG 3.2.6).
Typical fix: contextual help links, empty-state guidance, consistent help location.

## Coverage matrix (fill per audit)
| Flow \ Heuristic | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Sign-up | F01 | ✓ | F04 | | | | | | | |
✓ = checked, no issue; F## = finding IDs; blank = not checked yet (must be empty at the end).

## Severity scale (NN/g)
| | Meaning | Rule of thumb |
|---|---|---|
| 0 | Not a usability problem | Disagreement noted, no action |
| 1 | Cosmetic | Fix if time allows |
| 2 | Minor | Low priority; slows or annoys |
| 3 | Major | High priority; many users fail or struggle, or a WCAG A/AA blocker |
| 4 | Catastrophe | Fix before release; users can't complete a core task or lose data/money |
Factors: frequency, impact, persistence; also business/market impact. Rate independently; average across 3+ evaluators.
