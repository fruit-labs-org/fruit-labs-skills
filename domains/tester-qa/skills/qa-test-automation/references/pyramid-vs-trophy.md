# Pyramid vs trophy: choosing the test mix

| Level | Speed | Cost to write/maintain | Confidence per test | Typical tool |
|---|---|---|---|---|
| Static (types, lint) | instant | very low | low, broad | TypeScript, ESLint, mypy/ruff |
| Unit | ms | low | narrow | Vitest, pytest |
| Integration / component / API | 10–500 ms | medium | high for wiring | Vitest + Testing Library, pytest + test DB, Playwright `request` |
| E2E (browser) | seconds | high | highest for journeys | Playwright Test |
| Manual exploratory | minutes | per session | finds the unexpected | Charters |

## Pyramid (many unit → few E2E)
Use for libraries, back-end services, algorithms, data pipelines: logic is dense and easy to isolate.

## Trophy (static base, fat integration middle, thin E2E top)
Use for UI-heavy web apps where most bugs live in wiring (components + state + API). Test components the way users use them (by role/label), mock only the network edge.

## What goes where
- Pure rules (pricing, validation, permissions matrix) → unit, with BVA/EP data tables.
- DB queries, migrations, repository code → integration with a real DB engine (container or temp DB), not mocks.
- Service-to-service contracts → contract tests or schema validation in API tests.
- "Can a user complete checkout on a real browser?" → one E2E per critical journey + key negative.
- Visual layout → a few screenshot comparisons on stable pages, reviewed diffs.
- Accessibility → axe in component/E2E tests + manual checks (see qa-accessibility-testing).

## Budget heuristics
- PR pipeline under ~10 minutes total keeps developers running it.
- E2E count grows with journeys, not with features; when E2E > 15 min, shard (`--shard=1/4`) or push checks down a level.
- Delete tests that never failed and duplicate coverage of a lower level; keep the ones that encode bugs you've shipped before.
