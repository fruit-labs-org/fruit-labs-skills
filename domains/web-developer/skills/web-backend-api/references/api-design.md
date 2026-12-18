# API design conventions

## Resources and methods
- Plural nouns: `/v1/orders`, `/v1/orders/{id}`, sub-resources `/v1/orders/{id}/items`.
- `GET` list/read, `POST` create (201 + `Location`), `PATCH` partial update, `PUT` full replace, `DELETE` (204).
- Actions that aren't CRUD: `POST /v1/orders/{id}/cancel`.
- JSON field case: pick one (`snake_case` or `camelCase`) and never mix.
- Timestamps ISO 8601 UTC (`2026-12-18T10:00:00Z`); money as integer minor units + currency.

## Status codes
200, 201, 204 · 400 validation · 401 no/invalid auth · 403 authenticated but forbidden (use 404 to hide existence of other tenants' objects) · 404 · 409 conflict · 422 semantic validation (pick 400 or 422 and be consistent) · 429 with `Retry-After` · 500 unexpected · 503 dependency down.

## Errors: RFC 9457 problem details
```json
{ "type": "https://api.example.com/problems/validation",
  "title": "Validation failed", "status": 400,
  "detail": "2 fields are invalid", "instance": "/v1/orders",
  "errors": [{ "pointer": "/email", "message": "must be a valid email" }],
  "request_id": "01J..." }
```
Content-Type `application/problem+json`. RFC 9457 obsoletes RFC 7807.

## Pagination
- Cursor (keyset): `GET /v1/orders?limit=50&cursor=<opaque>` → `{ data: [...], next_cursor }`. Order by `(created_at desc, id desc)`; index that pair.
- Offset only for small admin tables.
- Max `limit` 100; default 20–50.

## Filtering and sorting
`?status=paid&created_after=2026-01-01&sort=-created_at`. Allow-list sortable/filterable fields.

## Idempotency
- `Idempotency-Key` header on POSTs that create money/side effects; store key + request hash + response for 24 h; same key + different body → 422.

## Versioning
- URL major version (`/v1`). Additive changes don't bump. Breaking changes → `/v2`, announce, `Deprecation` and `Sunset` headers on v1 (RFC 8594 for Sunset).

## Webhooks (outbound)
- Sign body with HMAC-SHA256 + timestamp header; receivers reject if older than 5 min. Retry with exponential back-off for ~24 h; include event ID for dedupe.

## OpenAPI 3.1
- Single source of truth in Git; generate types (`openapi-typescript`) or generate the spec from code (FastAPI, `@fastify/swagger`) — but pick one direction.
- Lint with Redocly CLI or Spectral in CI.
