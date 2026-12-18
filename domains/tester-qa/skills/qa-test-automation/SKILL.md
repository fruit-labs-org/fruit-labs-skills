---
name: qa-test-automation
description: Sets up and writes automated unit, integration and end-to-end tests with Playwright, pytest and Vitest. Covers choosing the tool by stack, the test pyramid vs trophy trade-off, project layout, fixtures, role-based locators, fixing flaky tests, GitHub Actions CI, and traces/screenshots as proof. Use when the user asks to "automate tests", "set up Playwright", "write E2E tests", "add unit tests", "pytest fixtures", "Vitest config", "my tests are flaky", "run tests in CI", or "test automation framework".
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Test automation (unit, integration, E2E)

You get a working, maintainable automated test suite: the right tool for the stack, a clear folder layout, isolated fixtures, resilient role-based selectors, a CI workflow that uploads reports and traces, and a short flake policy. Versions checked December 2026: Playwright 1.66, Vitest 5.x (needs Vite ≥ 6.4, Node ≥ 22.12), pytest 9.x (Python ≥ 3.10). Every claim of "tests pass" comes with the run output and, for E2E, the HTML report or trace.

## Intake

1. **Stack?** (language, framework, how the app starts locally). Default: read `package.json` / `pyproject.toml` and decide.
2. **What exists already?** (tests, CI, coverage). Default: keep the existing runner if it works; add, don't rewrite.
3. **Highest-risk flows?** (from the test plan). Default: sign-in, the main money/value path, data save, permissions.
4. **Where do E2E tests run against?** (local server, preview deploy, staging URL). Default: local server via `webServer` in CI; staging URL by `BASE_URL` for smoke.
5. **Browsers/devices?** Default: Chromium on every PR; WebKit + mobile viewport nightly.
6. **Test accounts and secrets?** Default: dedicated test users, credentials in CI secrets referenced by name (`E2E_USER_EMAIL`, `E2E_USER_PASSWORD`), never in code.

## Output levels

- `quick`: config + 1–3 tests for the riskiest flow + the command to run them.
- `standard` (default): layout, config, fixtures, 5–15 tests across levels, CI workflow, README section.
- `detailed`: standard plus auth state reuse, test data factories, API-level setup, a11y smoke, tagging (`@smoke`), sharding plan.
- `expert`: detailed plus flake dashboard approach, contract tests between services, visual comparisons with thresholds, test-impact selection.
- Audience: `beginner` comments every block; `pro` minimal comments; `client-ready` adds a one-page "how to run and read results".

## Workflow

1. **Choose the shape** (`references/pyramid-vs-trophy.md`):
   - Back-end/library heavy → **pyramid**: many unit, some integration, few E2E.
   - UI-heavy web app → **trophy**: most value in integration/component tests, thin E2E for critical journeys, static checks (types, lint) as the base.
   - Rule of thumb: E2E only for journeys whose failure would stop a release; 10–30 E2E tests beat 300 brittle ones.
2. **Choose the tool by stack**:
   - JS/TS unit and component → **Vitest** (Vite projects; Jest-compatible API). Keep Jest if already established and healthy.
   - Python unit/integration/API → **pytest** with fixtures and `parametrize`.
   - Browser E2E (any back-end) → **Playwright Test** (Chromium, Firefox, WebKit; auto-waiting; trace viewer).
   - API checks inside E2E → Playwright `request` fixture; pure API suites → pytest + `httpx`/`requests` or Vitest + `fetch`.
3. **Layout** (copy from `examples/`):
   ```
   tests/unit/…           # or co-located src/**/*.test.ts
   tests/integration/…
   e2e/  (Playwright testDir)  e2e/auth.setup.ts  e2e/*.spec.ts
   playwright.config.ts  vitest.config.ts  pyproject.toml
   .github/workflows/tests.yml
   ```
4. **Configure** from the examples: `examples/playwright/playwright.config.ts` (retries 2 on CI, `trace: 'on-first-retry'`, `screenshot: 'only-on-failure'`, `forbidOnly` on CI, `globalTimeout`), `examples/vitest/vitest.config.ts` (v8 coverage + thresholds), `examples/pytest/pyproject.toml` (`[tool.pytest]` native TOML in pytest 9; `--strict-markers`).
5. **Fixtures and data**: each test creates what it needs (factory fixture, API call, seed) and never depends on another test's leftovers. Log in once in a setup project and reuse `storageState`. pytest: `tmp_path`, factory fixtures, `yield` for teardown.
6. **Selectors**: `getByRole(role, { name })` first, then `getByLabel`, `getByText`, `getByTestId` (`data-testid`) for elements with no accessible name. Avoid CSS/XPath chains. If you can't find an element by role, that's often an accessibility bug: report it.
7. **Assertions**: web-first (`await expect(locator).toBeVisible()`, `toHaveText`, `toHaveURL`): they retry. Never `waitForTimeout(…)` as synchronisation.
8. **Run locally**: `npx playwright test`, `npx playwright test --ui` while writing, `npx vitest run`, `pytest -q`. Fix failures; then run E2E 3× (`npx playwright test --repeat-each=3`) to catch flakes before CI.
9. **CI**: `examples/github-actions/tests.yml`: unit job, then E2E job with `npx playwright install --with-deps`, artifacts uploaded with `if: ${{ !cancelled() }}`.
10. **Flake policy** (`references/flakiness.md`): a test that passes only on retry is reported as flaky, gets a ticket, and is fixed or quarantined (tagged, run separately) within an agreed time. Never silently raise retries.
11. **Review gate**: show the user the test list (titles mapped to requirement IDs) before writing a large suite; show green runs + report afterwards.

## Quality bar

- [ ] Each automated test traces to a requirement or risk ID in its title or tag.
- [ ] Tests are isolated: parallel and any-order runs pass (`fullyParallel: true` in Playwright; no shared mutable module state in pytest/Vitest).
- [ ] No fixed sleeps; all waits are web-first assertions or explicit events.
- [ ] Locators are role/label/test-id based; zero XPath; CSS only with a comment saying why.
- [ ] Secrets come from env vars/CI secrets by name; nothing sensitive in repo, traces or screenshots of real accounts.
- [ ] CI fails on `test.only`, uploads HTML report + traces on failure, has a timeout.
- [ ] E2E suite runtime on CI ≤ 10–15 min (shard if longer); unit suite ≤ 2–3 min.
- [ ] Flaky rate tracked; repeat-each 3× locally is green before merge.
- [ ] Coverage thresholds set for units (e.g. lines 80%, branches 70%) and not gamed with trivial tests.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Flaky "element not found" | Racing the app with sleeps or immediate checks | Web-first assertions; wait for the network response that matters (`page.waitForResponse`) |
| Tests pass alone, fail together | Shared users/data, order dependency | Unique data per test (factories, suffixes), setup via API, separate storage state per worker if mutating |
| Everything tested through the UI | Only E2E known | Push rules down to unit/API tests; keep E2E for the journey |
| Brittle CSS selectors break on restyle | Copied from DevTools | Role + accessible name; add `data-testid` where needed |
| Retries hide real bugs | Retries raised to "fix" CI | Report flaky tests; cap retries at 2 on CI; investigate traces |
| Test env differs from prod config | Feature flags, third parties | Stub third parties at the network edge (`page.route`) for determinism; keep one staging smoke against real integrations |
| Time-dependent failures at midnight/month end | Real clock | Fake timers (`vi.useFakeTimers()`, Playwright `page.clock`), fixed time zone in config |
| Huge snapshot files nobody reviews | Snapshot everything | Snapshot small, stable output; review diffs like code |

## Verify before done

- Show the command and its summary output for each suite (e.g. `24 passed (1.2m)`, `== 31 passed in 2.4s ==`, `Test Files 6 passed`).
- Run E2E with `--repeat-each=3` (or pytest `--count` only if `pytest-repeat` is already present) and show it's green.
- Break one assertion on purpose and confirm the test fails with a readable message, then restore it.
- Open the Playwright HTML report (`npx playwright show-report`) or a trace (`npx playwright show-trace <trace.zip>`) and attach a screenshot of a passing critical flow as proof.
- Confirm CI ran on a branch and artifacts were uploaded.

## Handover

- Test code + configs + CI workflow.
- `TESTING.md`: how to run each suite, env vars needed (names only), how to read reports and traces, flake policy.
- Latest run evidence: summary lines, report artifact link, screenshots of key passes.
- Bulleted status for the client: suites, counts, runtime, coverage, known flaky tests and their tickets.

## Examples

1. "Set up Playwright for our Next.js app and cover sign-up, login and checkout." → Config with `webServer`, auth setup project, 3–6 specs with role locators, CI workflow, report as proof.
2. "Our Playwright tests fail randomly in CI. Here's the trace." → Root cause from trace (race, shared data, animation), fix, repeat-each proof, flake policy.
3. "Add pytest tests for this FastAPI service with a test database." → Fixtures for app client and DB per test, parametrize for partitions, markers for integration, coverage command.
4. "We use Vite + React; what unit test setup should we use?" → Vitest config with jsdom/happy-dom, Testing Library pattern, coverage thresholds, npm scripts.

## References

- `references/pyramid-vs-trophy.md`: choosing the mix, cost per level, what belongs where. Step 1.
- `references/flakiness.md`: flake causes → fixes table, quarantine process. Steps 8–10.
- `references/ci-and-evidence.md`: sharding, caching, reports, traces, what to attach as proof. Steps 9 and verify.
- `examples/`: `playwright/` (config, setup, E2E, axe a11y), `vitest/`, `pytest/`, `github-actions/tests.yml`. Syntax-checked, not executed here.
- `references/sources.md`: official docs and versions.
