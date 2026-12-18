---
name: ux-heuristic-audit
description: Runs an expert UI/UX review - a heuristic evaluation against Nielsen's 10 usability heuristics with 0-4 severity ratings, plus WCAG 2.2 AA quick checks and automated axe scans - and delivers a findings report with annotated screenshots, evidence and a prioritised fix list. Use when the user asks to "review my UI", "audit this app/website", "UX audit", "heuristic evaluation", "what's wrong with this design", "accessibility check", "critique these screens", or shares screenshots, a Figma link or a URL and wants feedback.
license: MIT
metadata:
  author: Fruit Labs
  domain: ui-ux-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# UX heuristic audit

You get an evidence-based review, not opinions: every finding names the screen, shows an annotated screenshot, cites the heuristic or WCAG criterion it breaks, rates severity on Nielsen's 0–4 scale, and gives a concrete fix. Findings are prioritised by severity × reach ÷ effort so the team knows what to fix this sprint. The report separates what an expert review can show from what only user testing can prove.

## Intake

1. **What to review and how to access it?** URL, build, Figma/Penpot link or screenshots. Default: **live URL or staging with a test account**; no real customer data in screenshots.
2. **Which tasks/flows?** Default: **the 2–3 tasks that matter most to the business** (sign-up, core action, checkout). Auditing "everything" produces a long, shallow list.
3. **Who are the users?** Default: **first-time users on mobile**, plus one returning-user pass.
4. **Scope of accessibility?** Default: **WCAG 2.2 AA quick checks + axe scan**; a full conformance audit is a separate, larger job.
5. **Devices/browsers?** Default: **mobile 390 px (Safari/WebKit) and desktop 1440 px (Chromium)**.
6. **Output format?** Default: **Markdown report with screenshots folder**; slides on request.

## Output levels

- `quick`: top 10 findings with severity and fix, from one pass of one flow (screenshots inline).
- `standard` (default): full heuristic pass of 2–3 flows, WCAG 2.2 AA quick checks, axe results, report from the template, prioritised fix list.
- `detailed`: standard + 2–3 independent evaluator passes merged (severity = mean), competitor comparison on the same tasks, quick wins vs. structural fixes roadmap.
- `expert`: detailed + validation with 5 users on the top issues, before/after redesign of the 3 worst screens, re-audit after fixes.
- Audience: `beginner` explains each heuristic; `pro` gives the table; `client-ready` leads with an executive summary and annotated visuals, neutral tone.

## Workflow

1. **Set up.** Create `audit/` with `screenshots/` and copy `references/audit-report-template.md` to `audit/report.md`. Note date, build/version, devices, test account.
2. **Walk each task once as a user** without taking notes: get a feel for the flow, time it.
3. **Second pass, screen by screen,** against `references/heuristics-checklist.md` (Nielsen's 10). For each issue log: ID, screen, heuristic #, description of the observed problem, evidence (screenshot file, steps to reproduce), severity 0–4, fix, effort S/M/L.
4. **Screenshots:** capture the exact state (error shown, menu open). Annotate with a numbered red box matching the finding ID. Name files `F07-checkout-error.png`. Crop or blur any personal data.
5. **Accessibility quick checks** (`references/wcag22-quick-checks.md`): keyboard-only run, focus visible and not obscured, contrast spot checks, target size, zoom 200% / reflow 320 px, form labels and errors, alt text, headings, motion. Run axe (browser extension or `@axe-core/playwright` with tags `wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa`) and include rule IDs and counts.
6. **Rate severity** using frequency × impact × persistence (+ business impact):
   - 0 not a usability problem · 1 cosmetic · 2 minor, low priority · 3 major, high priority · 4 catastrophe, fix before release.
   With several evaluators, rate independently, then average. A WCAG A/AA failure that blocks a task for keyboard or screen reader users is at least 3.
7. **Prioritise:** sort by severity, then by how many users/flows hit it, then effort. Mark quick wins (severity ≥ 2, effort S). Group duplicates under one root cause (e.g. "no design tokens → inconsistent buttons").
8. **Positive findings:** list 3–5 things that work and must survive the redesign.
9. **Write the summary:** 5 bullets, top 3 fixes, what needs user testing to confirm.
10. **Review the report** for tone (describe the design, not the designers), and present it; offer a re-audit after fixes.

## Quality bar

- [ ] Every finding has: screen, heuristic or WCAG SC number, observed behaviour, evidence (screenshot or repro steps), severity 0–4, concrete fix, effort.
- [ ] All 10 heuristics were considered for each flow (checklist ticked, even if "no issue").
- [ ] Severity follows the 0–4 scale definitions; no "everything is a 4".
- [ ] WCAG 2.2 AA quick checks done incl. the 2.2 additions (2.4.11, 2.5.7, 2.5.8, 3.2.6, 3.3.7, 3.3.8).
- [ ] axe run documented (tool, version, pages, rule IDs, counts) and labelled as partial coverage.
- [ ] Screenshots annotated, named by finding ID, free of personal data.
- [ ] Fix list prioritised with quick wins flagged; root causes grouped.
- [ ] Report states limits: expert review predicts problems; user testing confirms them.
- [ ] Tone is neutral and specific; positives included.

## Common mistakes

- **Opinions dressed as findings** ("I don't like the blue"). Tie each item to a heuristic, standard or observed task failure, or drop it.
- **Vague fixes** ("improve clarity"). Write the change: "Rename 'Process' to 'Pay £24.00'; move total above the button."
- **Severity inflation.** If everything is critical, nothing is. Use the definitions and frequency.
- **Single evaluator, single pass.** Any single evaluator misses issues; use 3–5 independent evaluators for important products, or at least two passes on different days.
- **Auditing static screenshots only.** States (errors, loading, empty, focus) are where most problems hide. Use the live build when possible.
- **"axe says 0 issues, so it's accessible."** Automated tools catch a minority of WCAG failures. Keyboard and screen reader checks are required.
- **Reporting 80 cosmetic items** and burying the 3 blockers. Lead with severity 3–4.
- **Personal data in screenshots** (real names, emails, orders). Use a test account or blur.

## Verify before done

- Show the findings table sorted by priority with counts per severity.
- Show the heuristic coverage matrix (flows × 10 heuristics).
- Show axe output summary (rule ID, impact, count) for each audited page.
- Confirm every finding ID has a screenshot file or repro steps (`ls audit/screenshots` vs IDs).
- Re-read intake: the agreed flows, devices and audience are covered.

## Handover

- `audit/report.md` (executive summary, method, findings, prioritised fixes, positives, limits).
- `audit/screenshots/` annotated, named by finding ID.
- `audit/findings.csv` for import into the issue tracker (ID, title, severity, effort, heuristic/SC, screen, fix).
- Optional: axe JSON output, re-audit checklist.

## Examples

1. "Here's our app's onboarding (5 screenshots). What's wrong with it?" → findings table with heuristic, severity, fix per issue; annotated screenshots; top 3 fixes.
2. "Do a UX audit of our checkout at <staging URL>, mobile first." → full report from template, WCAG 2.2 AA quick checks, axe results, prioritised fixes with quick wins.
3. "Is our dashboard accessible?" → quick checks + axe scan with honest coverage statement, list of failures by SC, recommendation for a full audit if needed.
4. "Compare our sign-up flow with two competitors." → same tasks across three products, heuristic findings per product, step counts, what to borrow.

## References

- `references/heuristics-checklist.md`: Nielsen's 10 with concrete check questions and typical fixes. Read at step 3.
- `references/wcag22-quick-checks.md`: 20-minute accessibility pass incl. 2.2 criteria and axe usage. Read at step 5.
- `references/audit-report-template.md`: report and findings table template. Copy at step 1.
- `references/sources.md`: sources.
