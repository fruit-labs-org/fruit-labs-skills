# Model Context Protocol (MCP): essentials for builders

**Current spec revision: 2026-07-28** (previous: 2025-11-25). Always check `https://modelcontextprotocol.io/specification/latest` before starting, and pin the SDK version that implements the revision you target.

## What changed in 2026-07-28 (highlights from the official changelog)
- **Stateless core:**
  - Protocol-level sessions and the `Mcp-Session-Id` header are removed, along with the `initialize` handshake.
  - Every request carries its protocol version and client capabilities in `_meta`.
  - Servers **MUST** implement `server/discover`.
- **Streamable HTTP:**
  - POST requests carry the `Mcp-Method` and `Mcp-Name` headers.
  - The GET stream endpoint is replaced by `subscriptions/listen`.
  - SSE resumability (`Last-Event-ID`) is removed: a broken stream means the client re-issues the request with a new ID.
- **Multi Round-Trip Requests:** replace server-initiated requests (sampling, elicitation, roots). Results carry `resultType` (`complete` | `input_required`).
- **Tasks** moved to an official extension (`io.modelcontextprotocol/tasks`).
- **Cacheable results:** `ttlMs` and `cacheScope` are required on list/read/discover results. Return `tools/list` in a deterministic order.
- **Auth:**
  - Clients MUST validate `iss` in authorization responses (RFC 9207) when present.
  - Credentials are bound to the issuing authorization server.
  - `application_type` is required in dynamic registration.
- **Deprecated** (still works, but don't build new on it): Roots, Sampling, Logging, the HTTP+SSE transport, `includeContext` values `thisServer`/`allServers`, and OAuth Dynamic Client Registration (use Client ID Metadata Documents).
- **Errors:** resource-not-found is now `-32602`, and MCP's reserved range is `-32020..-32099`.

## Transports
- **stdio:** local servers launched by the client. Simplest and most private, limited to that client. Log to stderr, never stdout.
- **Streamable HTTP:** remote or shared servers. Use HTTPS, validate `Origin` (since 2025-11-25, invalid Origin gets 403), and require auth.

## Designing tools
- One tool per business action, with a narrow typed `inputSchema` (JSON Schema 2020-12 allowed). Return `structuredContent` plus a short text summary.
- Read tools first. Write tools must be idempotent (accept a client-supplied request key) and require confirmation for destructive actions.
- Descriptions are prompts: say when to use the tool and when not to. Keep names stable, since renames break callers and caches.
- Validate every argument server-side. Never pass model-supplied strings into shells, SQL or URLs without validation (SSRF, injection).
- Paginate large results and cap response size, because context is expensive.

## Security checklist (from the spec's Security Best Practices)
- [ ] **No token passthrough:** accept only tokens issued *for this server* (audience check). Use separate credentials for downstream APIs
- [ ] **Proxy servers using a static client ID:** per-client consent before forwarding to the third-party auth server. Exact `redirect_uri` match. Single-use, short-lived `state` set only after consent
- [ ] Consent cookies use the `__Host-` prefix and are Secure, HttpOnly, SameSite=Lax, signed and bound to `client_id`
- [ ] **SSRF (clients and auth servers fetching metadata URLs):** HTTPS only (loopback excepted in dev); block private, loopback and link-local ranges; validate redirects; consider an egress proxy. Use a library rather than hand-rolled IP parsing
- [ ] **State handles:** random and unguessable, bound server-side to the authenticated user, and never treated as authentication
- [ ] **Local servers:** the client shows the exact command and gets explicit consent. Sandbox with minimal privileges. Prefer stdio; if HTTP, require a token
- [ ] **Authorization URLs:** only `https` (or loopback `http` in dev) is allowed. Reject `javascript:`, `data:` and `file:`. Never open URLs via a shell
- [ ] **Scope minimisation:** a small baseline scope, step-up via `WWW-Authenticate` scope challenges, and no wildcard scopes
- [ ] Rate limiting and output size caps (OWASP LLM10). Tool results are treated as untrusted by the client (indirect prompt injection, OWASP LLM01)

## Test plan
- Unit-test each tool's validation and authz.
- Integration tests: wrong-audience token gets 401/403, missing token gets 401 with `WWW-Authenticate`, bad Origin gets 403, oversized args are rejected.
- Use the official inspector or conformance tooling where available, and test with at least one real client.
