# Tester and QA cheatsheet

## Plan
- Strategy = approach; plan = who, what, when. Test by risk: likelihood × impact.
- Define entry/exit criteria and what is out of scope.

## Design
- Equivalence classes, boundary values (min, min±1, max, max±1), decision tables, state transitions.
- Add error guessing: empty, huge, unicode, double-submit, back button, slow network.
- Each case: id, precondition, steps, expected result, data.

## Automate
- Many unit, fewer integration, few end-to-end. Automate stable, repeated, high-value checks.
- Flaky test: quarantine, find the cause, never retry forever.
- CI stores logs, screenshots and traces as evidence.

## Bugs
- Title says what failed where. Steps, actual, expected, environment, evidence.
- Severity = impact; priority = urgency. They differ.
- One bug per report; verify the fix in the same environment, then regress.

## Accessibility
- WCAG 2.2 AA: keyboard only, focus visible, contrast 4.5:1 text, labels, alt text, zoom 200%.
- Automated tools catch only part; do a screen-reader smoke test.

## Performance
- Define the goal first (users, p95 latency, error rate). Ramp, hold, spike.
- Core Web Vitals p75: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.

## Security
- OWASP Top 10 mapping, security headers, auth and access-control tests, dependency scan in CI.
- Test only systems you are authorised to test.

## Release
- Go/no-go gates each with proof; rollback plan tested; smoke test on production; watch window.
- Deploy report as a bulleted list: what, where, version, what remains.

## Non-code deliverables
- Measure specs (ffprobe), sample frames, read every text frame, check loudness (-14 LUFS web, ≤ -1 dBTP).
- Find missing frames in sequences; a human listens to audio.
- Never modify originals; re-run the full check after fixes.
