# Accessibility report template

## Header
- Product / version, environment URL (e.g. `https://staging.example.com`), test dates
- Standard: WCAG 2.2 Level AA
- Sample: pages/states tested
- Tools: axe-core version (from results JSON `testEngine.version`), browser + OS versions, AT pairs
- Statement: "This is a test report on a sample, not a legal conformance certification."

## Severity scale (map axe impact where it applies)
- Critical: blocks a task for a group of users (keyboard trap, unlabeled submit, inaccessible sign-in)
- Serious: task possible only with major effort or workaround (missing error association, contrast 2.5:1 on body text)
- Moderate: friction or confusion (heading order, vague link text)
- Minor: polish (redundant title attributes)

## Finding format
- ID: A11Y-012
- SC: 2.4.11 Focus Not Obscured (Minimum), AA
- Page / state: `/checkout`, cookie banner open
- Element: "Continue to payment" button (`button.btn-primary` near footer)
- Steps: 1. Open page 2. Tab to the button
- Expected: focused button at least partly visible
- Actual: sticky cookie banner fully covers the focused button
- User impact: keyboard users can't see where they are; may abandon checkout
- Severity: Serious
- Fix hint: add `scroll-padding-bottom` equal to the banner height, or make the banner non-sticky after dismissal
- Evidence: screenshot `a11y-012.png`
- Status / retest: open / fixed on <date> / verified

## Summary for the client (paste-ready bulleted list)
- Tested: <n> pages, <journeys>, on <browsers/AT>
- Automated (axe): <n> violations (critical n, serious n, moderate n, minor n)
- Manual: <n> issues across <n> success criteria
- Fix before launch: <top 3–5>
- Fix next sprint: <list>
- Retest planned: <date>
