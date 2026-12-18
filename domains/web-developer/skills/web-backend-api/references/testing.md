# Backend testing

## Pyramid
- Unit (fast, many): pure functions, permission rules, price/tax maths.
- Integration (most value): HTTP → handler → real Postgres. Each test in a transaction rolled back, or truncate between tests.
- Contract: responses validate against `openapi.yaml` (e.g. `jest-openapi`-style matchers, `schemathesis` for property-based fuzzing from the spec).
- E2E: a few happy paths through the deployed staging URL.

## Real Postgres in tests
- Local/CI: Testcontainers (`@testcontainers/postgresql`, `testcontainers[postgres]`) or a CI service container `postgres:18`.
- Run migrations once per test run; seed per test with factories.

## Authorization matrix test (generate it)
```ts
const roles = ["anon","viewer","member","admin","otherOrgAdmin"] as const;
const cases = [
  { method: "GET",    path: (o) => `/v1/projects/${o.id}`, allow: ["viewer","member","admin"] },
  { method: "PATCH",  path: (o) => `/v1/projects/${o.id}`, allow: ["member","admin"] },
  { method: "DELETE", path: (o) => `/v1/projects/${o.id}`, allow: ["admin"] },
];
for (const c of cases) for (const r of roles) it(`${r} ${c.method}`, async () => {
  const res = await call(c.method, c.path(project), tokenFor(r));
  expect(allowed(c, r) ? res.status < 400 : [401,403,404].includes(res.status)).toBe(true);
});
```
`otherOrgAdmin` must get 404 everywhere (BOLA).

## Python equivalent
```python
@pytest.mark.parametrize("role,expected", [("viewer",200),("other_org_admin",404),("anon",401)])
async def test_get_project(client, project, token_for, role, expected):
    r = await client.get(f"/v1/projects/{project.id}", headers=token_for(role))
    assert r.status_code == expected
```

## Other must-have tests
- Mass assignment: PATCH with `role: "admin"` → ignored or 400.
- Pagination: limit cap enforced; cursor stable with inserts.
- Rate limit: N+1th request → 429.
- Webhook: bad signature → 401; replayed event ID → no second side effect.
- Migrations: apply from empty DB in CI; for destructive changes, test on a copy of production-size data.

## Load
- k6 or Locust; state the target (e.g. 50 rps, p95 < 300 ms) and test on staging with production-like data volume.
