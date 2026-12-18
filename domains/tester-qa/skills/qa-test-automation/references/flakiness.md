# Flaky tests: causes and fixes

A flaky test passes and fails on the same code. Playwright marks a test "flaky" when it fails then passes on retry; treat that as a defect in the test or the app.

| Cause | Symptom in trace/log | Fix |
|---|---|---|
| Fixed sleeps / racing the UI | Action on element before data loaded | Web-first assertions; `await page.waitForResponse(...)` for the call that matters |
| Shared test data | Passes alone, fails in parallel | Unique data per test; API setup; isolate accounts per worker |
| Order dependency | Fails when run with `--shard` or alone | Each test sets its own preconditions; no cleanup reliance |
| Animations/transitions | Click lands on moving element | Wait for stable state assertion; reduce motion in test env (`reducedMotion: 'reduce'` in `use`) |
| Real time and time zones | Fails near midnight/month end, other TZ on CI | Fake clock (`page.clock`, `vi.useFakeTimers()`), set `timezoneId` / `TZ` |
| Third-party scripts (chat, analytics, payment widgets) | Random overlays, slow loads | Block or stub with `page.route`; test real integration in one staging smoke |
| Resource starvation on CI | Timeouts only in CI | Fewer workers on CI, shard across machines, raise specific timeouts not global ones |
| Non-deterministic ordering in API/DB | List assertions fail intermittently | Sort or assert on sets; add ORDER BY in the query under test |
| Test leaks (unclosed servers, mocks not restored) | Later tests behave oddly | `restoreMocks: true` in Vitest; fixtures with teardown (`yield`) in pytest |
| Real app race condition | Flake reproduces with `--repeat-each=20` | It's a product bug: file it with the trace |

## Process
1. Detect: CI report lists flaky tests; track count per week.
2. Reproduce: `npx playwright test path/to.spec.ts --repeat-each=20 --workers=4`.
3. Diagnose with the trace: timeline, network, console, DOM snapshot before/after action.
4. Fix or quarantine: tag `@quarantine`, exclude from the blocking job with `--grep-invert @quarantine`, run in a separate non-blocking job, ticket with owner and due date.
5. Never: increase global timeout/retries as the fix, or delete without a replacement test.
