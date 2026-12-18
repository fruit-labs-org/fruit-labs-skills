---
name: web-custom-app
description: Build a custom web application end to end with login, roles, a dashboard, a Postgres database and APIs, then ship it to a self-hosted server (Coolify) or a managed host. Covers stack choice (Next.js 16 + Postgres + Better Auth or Auth.js), RBAC, migrations, backups, SSL, staging and approval-gated deploys. Use when the user asks for a web app, SaaS, portal, internal tool, admin dashboard, CRM, booking system, member area, "app with login", or wants to continue or deploy one.
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Custom web app (auth, dashboard, DB, APIs)

You get a working, deployed web application: sign-in, roles, a responsive dashboard, a Postgres schema under version-controlled migrations, typed APIs, automated tests, nightly off-server backups with a proven restore, SSL on every domain, and project memory files so any agent can resume. The result meets OWASP ASVS 5.0 Level 1 (Level 2 if it holds personal or payment data), WCAG 2.2 AA on every screen, and Core Web Vitals "good" at p75.

## Intake

Ask only what changes the build. If the user says "you decide", use the default.

| # | Question | Default |
|---|---|---|
| 1 | Who uses it, and which roles exist? (e.g. owner, admin, staff, customer) | `admin` + `member`, one organisation per account |
| 2 | Sign-in method: email+password, magic link, Google/Microsoft SSO, passkeys? | Email+password with verification, plus Google; passkeys optional |
| 3 | Single tenant or many organisations (multi-tenant)? | Multi-tenant with an `organization_id` on every business table |
| 4 | Where does it run? Self-hosted (Coolify on a VPS), Vercel, Cloudflare? | Coolify on one VPS, Postgres as a standalone Coolify resource |
| 5 | Integrations: payments, email, file uploads, external APIs? | Transactional email (SMTP/provider via `SMTP_*` env vars), S3-compatible uploads |
| 6 | Data sensitivity: personal, health, payment, children? | Personal data → ASVS L2 controls, audit log, data export/delete |
| 7 | Mobile app later? | Yes → keep business logic behind a versioned JSON API, not only Server Actions |

## Output levels

- **quick**: clickable prototype on localhost, seeded data, one role, no deploy.
- **standard** (default): auth + RBAC, 3–6 CRUD modules, dashboard, migrations, tests on critical paths, staging + production deploy, backups.
- **detailed**: + audit log, org invitations, rate limiting, error monitoring, E2E suite in CI, data export/delete, admin impersonation with logging.
- **expert**: + ASVS L2 review, threat model, load test, PITR (WAL archiving), runbooks, SLOs.
- Audience switch: `beginner` (explain every step, plain words), `pro` (terse, commands only), `client-ready` (handover doc, screenshots, no jargon).

## Workflow

1. **Project memory first.** At repo root create `AGENTS.md` (stack, commands, layout, conventions, deploy), `MEMORY.md` (goal, in progress, next steps, decisions with reasons) and `CLAUDE.md` containing `@AGENTS.md`. Update `MEMORY.md` after every working feature or decision; the session can end without warning.
2. **Pick the stack** (see `references/stack-decisions.md`). Default:
   - Next.js 16.x (Active LTS) App Router, React 19, TypeScript strict, Tailwind CSS 4
   - Postgres 18 (19 is new; adopt once your host and extensions support it)
   - Drizzle ORM (SQL-first, light) or Prisma 7 (richer tooling, Rust-free client)
   - Better Auth (default; it now also maintains Auth.js) — Auth.js only for existing projects
   - Node 24 LTS or Node 26 LTS; pin in `.nvmrc` and `engines`
3. **Scaffold**: `npx create-next-app@latest app --ts --tailwind --eslint --app --src-dir`. Add `zod`, the ORM, the auth library, `vitest`, `@playwright/test`. Commit a `.env.example` listing every variable name, never values.
4. **Schema and migrations** (`references/data-and-migrations.md`):
   - Tables: `user`, `session`, `account`, `organization`, `membership(role)`, then business tables with `organization_id`, `created_at`, `updated_at`, soft-delete only where the business needs it.
   - Generate migrations (`drizzle-kit generate` / `prisma migrate dev`), review the SQL, commit it. Production runs only `migrate deploy`-style apply steps, never `push`.
   - Every foreign key gets an index. Money is `numeric`/integer minor units, never float. Times are `timestamptz`.
5. **Auth and RBAC** (`references/auth-and-rbac.md`):
   - Sessions in httpOnly, Secure, SameSite=Lax cookies. Email verification on. Rate-limit sign-in and reset.
   - Define permissions in one file (`src/lib/permissions.ts`): `can(user, action, resource)`.
   - Enforce **in the data access layer** (`src/server/dal/*`): every query takes the session and filters by `organization_id`. `proxy.ts` (was `middleware.ts`) only does cheap redirects; it is never the only check (CVE-2025-29927 showed why).
6. **APIs**: Server Actions for the app's own forms; Route Handlers under `/api/v1/*` for mobile/partners. Validate every input with zod, return typed errors, paginate lists, rate-limit writes. Follow `web-backend-api` for depth.
7. **Dashboard UI**: mobile-first layout (design at 360 px wide first), sidebar collapses to a bottom/top nav, tables become cards under 640 px. One spinner component for every loading state (buttons, route `loading.tsx`, async panels) — consistent, with `aria-live="polite"` text. Empty, error and no-permission states on every screen.
8. **Tests**: Vitest for permission rules and DAL (run against a real Postgres in Docker, not mocks); Playwright for sign-up → sign-in → create → edit → delete → sign-out, and one test per role proving it **cannot** reach another role's or org's data.
9. **Local demo before deploy.** Run `npm run build && npm start` locally, walk the user through it on localhost (or send screenshots), and get an explicit "go" before any deploy.
10. **Deploy** (`references/deploy-coolify.md`):
    - Create Postgres as a **standalone Coolify database resource**, not a service inside docker compose. The app connects via `DATABASE_URL` on the internal network; no public DB port.
    - App from Git (Nixpacks or Dockerfile with `output: "standalone"`), health check on `/api/health`, migrations run as a pre-deploy command.
    - Domain with SSL (Let's Encrypt via Coolify's proxy), `www` → apex redirect, HSTS after SSL works.
    - Scheduled backups on the DB resource to S3-compatible storage, daily, with retention; run one restore test into a scratch DB before go-live.
    - On Cloudflare instead: run `wrangler whoami` first and confirm the account before `wrangler deploy`.
11. **Report the deploy** as a bulleted list (never a table): what shipped, where (environment + URL), version/commit, migrations applied, what's left. Update `MEMORY.md`.

## Quality bar

- [ ] ASVS 5.0 V6/V7/V8: passwords hashed with Argon2id or bcrypt by the auth library; sessions rotate on sign-in; every endpoint checks authorization server-side
- [ ] OWASP API1 (BOLA): a test proves user A cannot read/update user B's or org B's record by changing an ID
- [ ] Every business query filters by `organization_id` from the session, never from the request body
- [ ] Inputs validated with a schema on the server; outputs never leak password hashes, tokens or internal IDs not needed
- [ ] Security headers: CSP, HSTS, `X-Content-Type-Options`, `Referrer-Policy`, `frame-ancestors`
- [ ] Secrets only in env vars on the host; `.env*` in `.gitignore`; `.env.example` complete
- [ ] Migrations in Git, applied automatically on deploy, reversible plan written for destructive ones
- [ ] Backups: scheduled, off-server, retention set, one restore tested and timed
- [ ] WCAG 2.2 AA: keyboard reachable, visible focus not hidden by sticky headers (2.4.11), targets ≥ 24×24 px (2.5.8), no cognitive test at login (3.3.8)
- [ ] Core Web Vitals p75: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 on the dashboard
- [ ] Usable at 360 px wide; one consistent spinner for loading
- [ ] SSL valid on every domain and subdomain; HTTP redirects to HTTPS
- [ ] `AGENTS.md` and `MEMORY.md` current

## Common mistakes

- **Auth only in middleware/proxy.** A header bug or a new route skips it. Fix: check in the DAL on every read and write; proxy is convenience only.
- **Trusting `orgId` from the client.** Leads to cross-tenant leaks (BOLA). Fix: derive org from the session membership; test it.
- **`db push` in production.** Drops or rewrites columns silently. Fix: generated, reviewed, committed migrations only.
- **Postgres inside the app's docker compose.** A redeploy or `compose down -v` can wipe it, and it gets no managed backups. Fix: standalone DB resource with its own backup schedule.
- **Backups never restored.** Dumps were empty or the wrong DB. Fix: restore into a scratch DB and count rows before calling it done.
- **Deploying straight from the agent's session.** The user sees changes live first. Fix: localhost demo → approval → deploy.
- **Several spinners and skeletons mixed.** Feels broken. Fix: one `<Spinner>` used everywhere.
- **Wrong Cloudflare account.** `wrangler` uses whichever login is active. Fix: `wrangler whoami` before every deploy.
- **Missing indexes on FK/org columns.** Fine on seed data, slow at 100k rows. Fix: index every FK and `(organization_id, created_at)`.
- **Email in dev goes to real users.** Fix: a dev mail catcher (Mailpit) and a `MAIL_MODE` guard.

## Verify before done

Run and show the output:
1. `npm run lint && npx tsc --noEmit && npx vitest run && npx playwright test` — all green.
2. The cross-tenant test fails when you temporarily remove the org filter (proves the test bites), then passes again.
3. `npm run build` with no warnings about dynamic usage you didn't intend.
4. Lighthouse (mobile) on sign-in and dashboard: Accessibility ≥ 95, Best Practices ≥ 95; `npx @axe-core/cli <url>` has 0 violations.
5. `curl -sI https://<domain>` shows `200`, `strict-transport-security`, `content-security-policy`; `http://` redirects to `https://`.
6. Backup listed in storage; restore into scratch DB; `select count(*)` on key tables matches production.
7. Re-read the intake answers; every role and module asked for exists.

## Handover

- Live URLs (production, staging), admin account creation steps (no passwords in docs)
- `README.md` (run locally), `AGENTS.md`, `MEMORY.md`, `.env.example`
- Roles and permissions matrix (`docs/permissions.md`)
- Backup schedule, storage location (by name), restore runbook with the tested time
- Deploy report as bullets: what, where, version, what's left

## Examples

1. "Build me a booking portal where clinics manage appointments and patients log in to see theirs." → multi-tenant app, roles `owner/staff/patient`, calendar module, email reminders, ASVS L2 because health-adjacent data.
2. "I need an internal dashboard for our sales team with a login and a leads table we can filter and export." → single tenant, Google SSO, leads CRUD with server-side pagination, CSV export, deployed on Coolify.
3. "Continue the member portal — add an admin panel and deploy it to staging." → read `AGENTS.md`/`MEMORY.md`, add admin role and screens, localhost demo, deploy to staging after approval, bulleted report.
4. "Make a SaaS starter with orgs, invites and Stripe subscriptions." → org + invitation flow, billing webhook handler with signature checks, plan-gated permissions.

## References

- `references/stack-decisions.md` — choosing framework, ORM, auth library, host; read at step 2.
- `references/auth-and-rbac.md` — session, RBAC model, DAL pattern, tests; read at step 5.
- `references/data-and-migrations.md` — schema rules, migration workflow, multi-tenancy; read at step 4.
- `references/deploy-coolify.md` — Coolify app + standalone Postgres, SSL, backups, restore, deploy report; read at step 10.
- `references/sources.md` — all URLs.
