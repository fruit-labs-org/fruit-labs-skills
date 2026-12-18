---
name: web-backend-api
description: Design, build, secure and test a backend API in Node.js (TypeScript) or Python with PostgreSQL. Covers REST/OpenAPI design, auth (sessions, JWT, OAuth/OIDC, API keys), authorization, validation, migrations, rate limiting, logging, tests and deployment, checked against OWASP API Security Top 10 and ASVS 5.0. Use when the user asks for an API, backend, REST endpoints, webhooks, a FastAPI or Express/Fastify/Hono service, database design, "connect my app to Postgres", API security review, or backend tests.
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Backend and API engineering (Node / Python, Postgres)

You get a versioned HTTP API with an OpenAPI contract, Postgres schema under migrations, server-side authentication and object-level authorization, input validation, rate limits, structured logs, a test suite that runs against a real database, and a deploy that keeps the database as a separate resource with backups. The standard is OWASP API Security Top 10 (2023), OWASP ASVS 5.0 Level 1 (Level 2 for personal or payment data) and RFC 9457 problem details for errors.

## Intake

| # | Question | Default |
|---|---|---|
| 1 | Language: TypeScript or Python? (team skill decides) | TypeScript on Node 24/26 LTS with Fastify or Hono; Python 3.14 + FastAPI if the team is Python or there's ML/data work |
| 2 | Who calls it: own web app, mobile app, partners, public? | Own web + mobile → session cookies for web, OAuth/OIDC tokens for mobile |
| 3 | Style: REST, GraphQL, RPC (tRPC)? | REST + OpenAPI 3.1 (easiest for third parties and mobile) |
| 4 | Data: main entities, expected volume, multi-tenant? | Postgres 18, multi-tenant via `organization_id` |
| 5 | Async work: emails, webhooks, reports, imports? | A Postgres-backed job queue (pg-boss / Procrastinate) before adding Redis |
| 6 | Hosting? | Container on Coolify; Postgres as a standalone resource with scheduled S3 backups |

## Output levels

- **quick**: one endpoint or fix, with a test.
- **standard** (default): OpenAPI spec, CRUD for core resources, auth, authz tests, migrations, CI, deploy.
- **detailed**: + webhooks (signed), job queue, idempotency keys, pagination/filtering conventions, observability (OpenTelemetry), load test.
- **expert**: + ASVS L2 mapping, threat model, contract tests for consumers, PITR backups, SLOs and alerting.
- Audience: `beginner`, `pro`, `client-ready` (API docs portal + Postman/Bruno collection).

## Workflow

1. **Project memory**: read/create `AGENTS.md` and `MEMORY.md`; log decisions (framework, auth model) with reasons.
2. **Contract first** (`references/api-design.md`): write `openapi.yaml` (3.1) with resources, error shape (RFC 9457 `application/problem+json`), pagination (cursor), auth schemes. Review with the user before coding.
3. **Scaffold** (`references/stacks.md`):
   - Node: Fastify or Hono + zod (or TypeBox) + Drizzle/Prisma 7 + Vitest + Supertest/`app.inject`.
   - Python: FastAPI + Pydantic v2 + SQLAlchemy 2 (async) + Alembic + pytest + httpx; `uv` for env and lockfile.
   - Pin runtime: `.nvmrc` / `.python-version`; lockfile committed.
4. **Database**: migrations from day one (`drizzle-kit generate`, `prisma migrate dev`, `alembic revision --autogenerate` → review SQL). Constraints and indexes in the DB. Use a pooled connection (pgBouncer or driver pool sized ≤ DB `max_connections` / instances).
5. **Authentication** (`references/security.md`): cookie sessions for first-party browsers; short-lived JWT access tokens (≤ 15 min) + rotating refresh tokens, or opaque tokens, for mobile; OAuth 2.1/OIDC with PKCE for third parties; hashed API keys (store SHA-256 of the key, show once) for server-to-server.
6. **Authorization in every handler/service**: load the object, then check the caller may act on **that object** (BOLA) and **those fields** (mass assignment). Deny by default. Never trust `user_id`/`org_id` from the body.
7. **Validation and limits**: schema-validate body, query, params and headers; cap page size (≤ 100), body size, string lengths, array lengths; rate-limit per user and per IP; timeouts on outbound calls; SSRF allow-list for any URL the user supplies.
8. **Errors and logging**: problem+json with stable `type` codes; no stack traces to clients. Structured JSON logs (pino / structlog) with request ID; never log secrets, tokens or full card/ID numbers.
9. **Tests** (`references/testing.md`): unit for pure logic; integration against real Postgres (Testcontainers or a Docker service in CI) with transactions rolled back per test; authz matrix tests (each role × each endpoint); contract test that responses match `openapi.yaml`.
10. **Deploy**: Dockerfile (non-root user, multi-stage), health (`/healthz`) and readiness (`/readyz` checks DB) endpoints, migrations as a pre-deploy step. DB as a standalone resource, not inside the app's compose; daily off-server backups; restore test. SSL on every domain. Show on localhost or staging first; deploy only after approval; report as bullets (what, where, version, what's left). On Cloudflare Workers, run `wrangler whoami` first.

## Quality bar

OWASP API Security Top 10 (2023), each a yes/no:
- [ ] API1 BOLA: test proves cross-user/cross-org object access returns 404
- [ ] API2 Broken Authentication: login/reset rate-limited; tokens expire; refresh rotation with reuse detection
- [ ] API3 Broken Object Property Level Authorization: response DTOs whitelist fields; writes whitelist fields (no mass assignment of `role`, `is_admin`, `price`)
- [ ] API4 Unrestricted Resource Consumption: page size cap, body size cap, rate limits, timeouts, upload size/type limits
- [ ] API5 Broken Function Level Authorization: admin routes checked by role server-side, tested with a non-admin token
- [ ] API6 Sensitive Business Flows: abuse controls on signup, checkout, voting, OTP (limits, CAPTCHA-free friction like email verification, anomaly checks)
- [ ] API7 SSRF: user-supplied URLs fetched only via allow-list; block private/link-local ranges and redirects to them
- [ ] API8 Security Misconfiguration: CORS allow-list (no `*` with credentials), security headers, debug off, default creds removed
- [ ] API9 Improper Inventory Management: versioned paths (`/v1`), OpenAPI up to date, old versions have sunset dates, no forgotten staging hosts exposed
- [ ] API10 Unsafe Consumption of APIs: validate third-party responses, TLS verify on, timeouts, verify webhook signatures

ASVS 5.0 and engineering:
- [ ] V2 validation and business logic; V4 API and web service; V6 authentication; V7 sessions; V8 authorization; V9 self-contained tokens (alg pinned, `exp`/`aud`/`iss` checked); V13 configuration (secrets from env/secret store); V16 logging
- [ ] SQL only via parameterised queries / ORM (no string concatenation)
- [ ] Errors are RFC 9457 problem+json; 4xx vs 5xx correct
- [ ] Integration tests run against real Postgres in CI and pass
- [ ] p95 latency for main reads < 300 ms at expected load (state the load)
- [ ] Backups scheduled off-server and one restore tested

## Common mistakes

- **Authorization by route only.** `GET /orders/:id` checks "logged in" but not "owns order 123". Fix: object-level check in the service, tested.
- **Returning ORM entities.** Leaks `password_hash`, internal flags. Fix: explicit response schemas.
- **Accepting the whole body into `update()`.** Users set `role=admin`. Fix: allow-listed input schema per operation.
- **JWT in localStorage for a first-party web app.** XSS steals it. Fix: httpOnly cookie session; JWT only where cookies don't fit.
- **`alg: none` / unpinned algorithm, no `aud` check.** Token forgery or token reuse across services. Fix: pin algorithm, verify `iss`, `aud`, `exp`.
- **Mocked DB in tests.** Migrations, constraints and SQL bugs slip to prod. Fix: real Postgres in tests.
- **Offset pagination on big tables.** Slow and inconsistent. Fix: keyset/cursor pagination on `(created_at, id)`.
- **Webhooks processed twice.** Providers retry. Fix: store event IDs, idempotent handlers, verify signature and timestamp.
- **Connection storms.** Each serverless instance opens 10 connections. Fix: pooler (pgBouncer/Hyperdrive) and small pools.
- **DB inside the app's compose file.** Lost on teardown, no backups. Fix: standalone DB resource.

## Verify before done

Show output of:
1. Test suite (unit + integration + authz matrix) green, with coverage on services ≥ 80 %.
2. OpenAPI lint (`npx @redocly/cli lint openapi.yaml`) clean, and the contract test passing.
3. A manual BOLA probe: request another org's resource with a valid token → 404.
4. `curl -i` showing problem+json on a validation error, 401 without token, 403/404 correctly, 429 after the limit.
5. Dependency audit: `npm audit --omit=dev` / `pip-audit` — no high/critical unaddressed.
6. Health/readiness 200 on the deployed URL over HTTPS; backup present and restore tested.

## Handover

- `openapi.yaml` + rendered docs URL; Bruno/Postman collection
- `README.md` (run, test, migrate), `AGENTS.md`, `MEMORY.md`, `.env.example`
- Auth model and role matrix; API key / token rotation steps
- Backup and restore runbook; deploy report bullets

## Examples

1. "Build a REST API for our mobile app: users, products, orders, with login." → OpenAPI, Fastify + Drizzle, OIDC/token auth for mobile, BOLA tests, deployed container + standalone Postgres.
2. "Write a FastAPI service that receives Stripe webhooks and updates orders in Postgres." → signature verification, idempotency table, Alembic migrations, pytest with real Postgres.
3. "Review our Express API for security issues." → OWASP API Top 10 walkthrough with findings by severity, failing tests that reproduce each, fixes.
4. "Add rate limiting and pagination to our API." → per-user/IP limits with 429 + `Retry-After`, cursor pagination, docs updated.

## References

- `references/api-design.md` — REST conventions, errors, pagination, versioning, idempotency; step 2.
- `references/stacks.md` — Node vs Python stack choices and scaffolds; step 3.
- `references/security.md` — auth models, tokens, ASVS 5.0 chapter map, headers, SSRF; steps 5–7.
- `references/testing.md` — test pyramid, real-DB integration tests, authz matrix; step 9.
- `references/sources.md` — all URLs.
