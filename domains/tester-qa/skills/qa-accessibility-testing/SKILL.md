---
name: qa-accessibility-testing
description: Tests websites and web apps against WCAG 2.2 Level AA with automated scans (axe-core, @axe-core/playwright, axe browser extension, Lighthouse) plus the manual checks automation misses, including keyboard, focus order and visibility, VoiceOver/NVDA screen reader smoke tests, 200% zoom and 320 px reflow, contrast 4.5:1 and 3:1, 24x24 target size, and accessible authentication. Reports findings per success criterion. Use when the user asks for an "accessibility audit", "a11y test", "WCAG check", "is my site accessible", "screen reader test", "ADA / EAA compliance check", or "axe report".
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Accessibility testing (WCAG 2.2 AA)

You get an accessibility test report that a developer can act on and a client can understand: automated axe results plus a manual WCAG 2.2 AA pass on the key pages and journeys, every finding mapped to a success criterion, with severity, evidence (screenshot, element, steps) and a fix hint. Automated tools find a large share of issues by volume (Deque's audit data puts it at about 57%) but can fully test only a minority of criteria, so the manual pass is not optional. This is testing, not legal certification: for compliance claims (ADA, EAA/EN 301 549, Section 508) recommend review by a qualified accessibility auditor.

## Intake

1. **Which pages and journeys?** Default: home, one content page, main form (sign-up/contact), sign-in, the money path (checkout/booking), search, and any modal/menu component. 5–10 screens is a solid sample.
2. **Target standard?** Default: WCAG 2.2 Level AA (W3C Recommendation, updated 12 Dec 2024).
3. **Environment?** Default: staging URL `https://staging.example.com`; a test account for logged-in pages.
4. **Assistive tech coverage?** Default: VoiceOver + Safari on macOS and iOS; NVDA + Chrome or Firefox on Windows if a Windows machine is available.
5. **Report format?** Default: Markdown report grouped by success criterion + a paste-ready bulleted summary.

## Output levels

- `quick`: axe scan of 3–5 URLs + keyboard walk of one journey; bulleted top issues.
- `standard` (default): axe on all sampled pages + full manual checklist (`references/manual-checklist.md`) on each + screen reader smoke test of the main journey; report by SC.
- `detailed`: standard plus component library check, forms and error handling deep dive, mobile (iOS/Android) checks, retest plan.
- `expert`: detailed plus WCAG-EM style sampling statement, conformance table for every AA criterion (pass/fail/not applicable), CI integration of axe with a no-new-violations gate.
- Audience: `beginner` explains each SC in one line; `pro` lists SC numbers only; `client-ready` leads with impact on users and a prioritised fix list.

## Workflow

1. **Sample**: list the pages/states (open menu, modal, error state, logged in). Record browser and OS versions.
2. **Automated scan** (pick what's available, no installs needed for the extension route):
   - In an existing Playwright suite: `@axe-core/playwright` with tags `['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']` (template in `qa-test-automation/examples/playwright/tests/a11y.spec.ts`). Attach the JSON results.
   - Manually: axe DevTools browser extension, or Lighthouse's Accessibility category (`--only-categories=accessibility`), which runs a subset of axe rules.
   - Treat `violations` as findings, `incomplete` ("needs review") as manual checks, never as passes.
3. **Keyboard pass** (no mouse): Tab/Shift+Tab through every interactive element; Enter/Space activate; Esc closes dialogs; arrow keys inside menus/tabs/radios. Check: everything reachable (2.1.1), no trap (2.1.2), logical order (2.4.3), focus always visible (2.4.7), focused element not fully hidden by sticky headers/cookie banners (2.4.11), skip link works (2.4.1).
4. **Screen reader smoke test** (`references/screen-reader-smoke.md`): VoiceOver (Cmd+F5 on macOS) and/or NVDA. Navigate by headings, landmarks, form fields; complete the main journey. Check names, roles, states, error announcements (4.1.2, 1.3.1, 3.3.1, 4.1.3).
5. **Visual checks**:
   - Contrast: text 4.5:1, large text (≥ 24 px, or ≥ 18.66 px bold) 3:1 (1.4.3); UI component boundaries, focus indicators and meaningful icons 3:1 (1.4.11). Measure with a contrast checker on the real rendered colours, including hover/focus/disabled-with-meaning and text over images.
   - Zoom to 200%: no loss of content or function (1.4.4). Viewport 320 CSS px wide (or 400% zoom at 1280 px): no horizontal scrolling for text content (1.4.10).
   - Text spacing bookmarklet/CSS (line height 1.5, paragraph 2×, letter 0.12, word 0.16): nothing clipped (1.4.12).
   - Target size: pointer targets ≥ 24×24 CSS px or spaced so a 24 px circle around each doesn't overlap another (2.5.8). Measure in DevTools; zoom doesn't change CSS px.
6. **WCAG 2.2 additions** to check explicitly: 2.4.11 Focus Not Obscured (Minimum), 2.5.7 Dragging Movements (single-pointer alternative), 2.5.8 Target Size (Minimum), 3.2.6 Consistent Help, 3.3.7 Redundant Entry, 3.3.8 Accessible Authentication (Minimum): no cognitive test such as transcribing a code or solving a puzzle without an alternative; allow paste and password managers.
7. **Media and content**: alt text quality (1.1.1), captions for prerecorded video (1.2.2), audio description or transcript (1.2.3/1.2.5), no autoplay audio > 3 s without control (1.4.2), no flashing > 3 per second (2.3.1), page titles (2.4.2), language set (3.1.1), link purpose (2.4.4).
8. **Write findings** with `references/report-template.md`: SC number + name + level, page, element, steps, expected vs actual, user impact, severity, fix hint, evidence.
9. **Review gate**: share the top findings with the client/dev lead before writing the full report, to confirm scope and avoid reporting known, already-scheduled fixes.
10. **Retest** fixed items and record pass/fail with date.

## Quality bar

- [ ] Every finding cites a WCAG 2.2 SC number, name and level (A/AA).
- [ ] axe run with WCAG 2.2 AA tags on every sampled page; 0 unexplained `violations`; every `incomplete` item resolved manually.
- [ ] Keyboard: all functionality operable, no traps, visible focus, focus not fully obscured (2.1.1, 2.1.2, 2.4.7, 2.4.11).
- [ ] Contrast measured, not eyeballed: 4.5:1 / 3:1 / 3:1 non-text (1.4.3, 1.4.11).
- [ ] 200% zoom and 320 px reflow checked on every sampled page (1.4.4, 1.4.10).
- [ ] Targets ≥ 24×24 CSS px or spaced (2.5.8); dragging has an alternative (2.5.7).
- [ ] Forms: labels, error identification and suggestion, status messages announced (1.3.1, 3.3.1, 3.3.3, 4.1.3); sign-in passes 3.3.8.
- [ ] Screen reader journey completed with at least one AT/browser pair; pairs and versions recorded.
- [ ] Report states the sample, tools and versions, and that it isn't a legal certification.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| "Lighthouse 100, so we're accessible" | Score treated as conformance | Lighthouse/axe find a subset; run the manual checklist and say so in the report |
| `incomplete` results ignored | Seen as noise | They're "needs review": check each manually and record the result |
| Contrast checked on the design file only | Real CSS differs (opacity, overlays) | Measure rendered colours in the browser, including states |
| Focus visible but hidden under sticky header | Only tabbing near the top | Tab through long pages; check 2.4.11 with sticky headers/banners open |
| Screen reader tested with mouse hover | Not how users navigate | Use headings (VO+Cmd+H / NVDA H), landmarks, Tab, form mode |
| `aria-label` sprinkled everywhere | "ARIA fixes accessibility" | Native HTML first; ARIA only to fill gaps; wrong ARIA is worse than none |
| Icon buttons 16×16 tight in toolbars | Design density | Increase hit area with padding or spacing to meet 2.5.8 |
| OTP/CAPTCHA blocks password managers or paste | Security theatre | Allow paste/autofill; offer an alternative that isn't a cognitive test (3.3.8) |
| Findings without steps | Written from memory | Each finding has URL, element, steps, screenshot/video |

## Verify before done

- Show the axe output summary per page (violations count by impact: critical/serious/moderate/minor) and attach JSON.
- Re-run axe after fixes and show the diff.
- Show the completed manual checklist with a result for each item (pass/fail/N/A) per page.
- Include at least one screenshot per failed finding and the screen reader pairs used.
- Proofread: every SC number matches its name (e.g. 2.5.8 = Target Size (Minimum)).

## Handover

- `a11y-report.md` (by SC, prioritised) + `axe-results/*.json`.
- Completed `manual-checklist.md` per page.
- Paste-ready bulleted summary: scope, tools, counts by severity, top 5 fixes, retest date.
- Optional: axe Playwright test added to CI with a "no new violations" rule.

## Examples

1. "Run an accessibility check on https://staging.example.com: home, sign-up and checkout." → axe on 3 pages + keyboard + VoiceOver journey; report grouped by SC with top fixes.
2. "Is our login WCAG 2.2 compliant? We use an SMS code and a CAPTCHA." → 3.3.8 analysis (paste/autofill for code, CAPTCHA alternative), keyboard and error checks, fixes.
3. "Add accessibility tests to our Playwright suite." → AxeBuilder spec with 2.2 AA tags, attachments, exclusions documented, CI gate; reminder of manual checks.
4. "Client-ready a11y summary for the redesign before launch." → Short report: what was tested, issues by user impact, must-fix-before-launch list.

## References

- `references/manual-checklist.md`: per-page WCAG 2.2 AA manual checklist with SC numbers. Steps 3–7.
- `references/screen-reader-smoke.md`: VoiceOver and NVDA key commands and a 10-minute script. Step 4.
- `references/report-template.md`: finding format, severity scale, bulleted summary. Step 8.
- `references/sources.md`: WCAG 2.2, Understanding docs, axe docs, Deque coverage study.
