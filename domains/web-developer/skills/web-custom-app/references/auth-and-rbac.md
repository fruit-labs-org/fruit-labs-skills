# Auth and RBAC

## Session rules (ASVS 5.0 V6 Authentication, V7 Session Management)
- Cookie: `HttpOnly; Secure; SameSite=Lax; Path=/`; name prefixed `__Host-` when no Domain attribute is needed.
- Rotate session ID on sign-in and privilege change; revoke all sessions on password change.
- Idle timeout 30 min–24 h depending on risk; absolute timeout 7–30 days. Admin panels: shorter.
- Password hashing via the auth library (Argon2id or bcrypt/scrypt). OWASP baseline for Argon2id: m=19 MiB, t=2, p=1 (check the live cheat sheet).
- Min length 8 (15 if no MFA per NIST SP 800-63B), max ≥ 64, allow paste and password managers, block breached passwords (k-anonymity API) when possible.
- Generic messages: "Email or password is incorrect". Same response time for unknown users.
- Rate limit: per IP and per account on sign-in, reset, verification resend (e.g. 5/min/account, exponential back-off).
- WCAG 2.2 SC 3.3.8: no puzzles or transcription at login; allow paste, password managers, passkeys, magic links.

## RBAC model
```
organization(id, name, slug)
membership(user_id, organization_id, role)  -- unique(user_id, organization_id)
role ∈ {owner, admin, member, viewer}        -- start small
```
Permissions as data, checked in one place:
```ts
// src/lib/permissions.ts
const matrix = {
  owner:  ["*"],
  admin:  ["project:read","project:write","member:invite","billing:read"],
  member: ["project:read","project:write"],
  viewer: ["project:read"],
} as const;
export function can(role: Role, action: Action) {
  const p = matrix[role]; return p.includes("*") || p.includes(action);
}
```
Ownership rules (e.g. "members edit only their own drafts") go in the DAL, not the matrix.

## Data access layer (DAL) pattern
```ts
// src/server/dal/projects.ts
import "server-only";
export async function listProjects() {
  const s = await requireSession();                 // throws/redirects if none
  assert(can(s.role, "project:read"));
  return db.select().from(projects)
    .where(eq(projects.organizationId, s.organizationId))
    .orderBy(desc(projects.createdAt)).limit(50);
}
```
- `import "server-only"` stops accidental client import.
- Server Actions call DAL functions, never the DB directly.
- Return DTOs: pick fields; never return the row with secrets.
- Server Actions are public HTTP endpoints: validate args with zod and re-check auth inside each.

## Proxy (`proxy.ts`)
- Use for: redirect unauthenticated users to `/sign-in`, locale, headers.
- Never the only gate. CVE-2025-29927 (fixed in 15.2.3 etc.) let a crafted `x-middleware-subrequest` header skip middleware on self-hosted apps.

## Tests that must exist
1. Viewer cannot call a write action (expect 403).
2. User of org A requesting org B's record ID gets 404 (not 403 — don't confirm existence).
3. Removed member's session can no longer read org data.
4. Password reset token is single-use and expires (≤ 1 h).

## Audit log (detailed+)
`audit_log(id, organization_id, actor_user_id, action, target_type, target_id, ip, user_agent, created_at, meta jsonb)` — append-only; log role changes, exports, deletes, impersonation, sign-ins.
