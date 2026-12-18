# Stack choices (Dec 2026; check registries before pinning)

## Runtimes
- Node.js: 24 LTS (maintenance from Oct 2026, EOL Apr 2028) or 26 LTS (from Oct 2026, EOL Apr 2029). Node 20 EOL Apr 2026.
- Python: 3.14 (released Oct 2025; 3.14.x maintenance). Free-threaded build officially supported (PEP 779) but don't depend on it for web workloads yet.

## Node (TypeScript)
| Framework | Use when |
|---|---|
| Fastify | Default for standalone APIs: fast, schema-based validation, mature plugins (`@fastify/rate-limit`, `@fastify/helmet`, `@fastify/swagger`) |
| Hono | Multi-runtime (Node, Workers, Bun, Deno), tiny; good for edge |
| NestJS | Large teams wanting DI/modules conventions |
| Express 5 | Existing codebases; fine but fewer built-ins |
| Next.js Route Handlers | API lives with a Next.js app and is small |
ORM: Drizzle (0.45.x stable, 1.0 RC) or Prisma 7. Validation: zod. Logging: pino. Jobs: pg-boss (Postgres) or BullMQ (Redis).

Scaffold (Fastify):
```bash
npm init -y && npm i fastify @fastify/helmet @fastify/rate-limit @fastify/cors zod drizzle-orm postgres pino
npm i -D typescript tsx vitest drizzle-kit @types/node
```

## Python
| Framework | Use when |
|---|---|
| FastAPI (0.16x; pin exact) | Default: typed, OpenAPI generated, async |
| Django + DRF / Django Ninja | Need admin panel, ORM migrations, auth out of the box |
| Litestar | FastAPI alternative with more built-ins |
Stack: Pydantic v2, SQLAlchemy 2.x async + asyncpg, Alembic, structlog, pytest + httpx `AsyncClient`, Procrastinate/Celery for jobs. Recent FastAPI releases dropped Python 3.10 support.

Scaffold:
```bash
uv init api && cd api
uv add fastapi "uvicorn[standard]" "sqlalchemy[asyncio]" asyncpg alembic pydantic-settings structlog
uv add --dev pytest pytest-asyncio httpx pip-audit
alembic init -t async migrations
```

## Postgres
- 18 for new projects (19 announced Nov 2026 — adopt after host/extension support). Keep on the latest minor.
- Pool: `max_connections` (default 100) ÷ app instances, minus headroom; use pgBouncer in transaction mode for many instances (watch prepared statements).
- Extensions worth knowing: `pg_trgm` (fuzzy search), `citext` (case-insensitive email), `pgcrypto`.

## Container
```dockerfile
FROM node:24-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev
FROM node:24-slim
WORKDIR /app
ENV NODE_ENV=production
COPY --from=build /app ./
USER node
EXPOSE 3000
CMD ["node", "dist/server.js"]
```
