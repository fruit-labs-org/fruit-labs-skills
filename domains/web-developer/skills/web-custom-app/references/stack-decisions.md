# Stack decisions (verified Dec 2026)

Check npm / official release pages before pinning; versions move monthly.

## Framework
| Use | When |
|---|---|
| **Next.js 16.x** (Active LTS; 15.x is Maintenance LTS) | Default. One codebase for UI + API, Server Components, Server Actions, good hosting options. |
| React + Vite SPA + separate API | App is fully behind login, no SEO, team already has an API (Node/Python). Simpler mental model, no server rendering. |
| Remix/React Router 7, SvelteKit, Nuxt | Team already knows them. Same patterns apply. |

Next.js 16 notes:
- `middleware.ts` is renamed `proxy.ts` (export `proxy`), runs on Node.js runtime. `use cache` has no effect inside proxy.
- Turbopack is the default bundler for dev and build.
- Cache Components: `cacheComponents: true` in `next.config.ts` + `"use cache"` directive; replaces `experimental.dynamicIO`/`ppr`.
- Self-hosting: `output: "standalone"` gives a minimal Node server for Docker.

## Database
- **Postgres 18** default. PostgreSQL 19 was announced Nov 2026 (not independently verified here); wait for your host image and extensions.
- Always apply the latest minor (18.4 fixed several CVEs).
- Managed (Neon, Supabase, RDS) when nobody will run backups/upgrades; self-hosted standalone resource on Coolify when you control the VPS.

## ORM
| ORM | Pick when | Watch out |
|---|---|---|
| **Drizzle** (0.45.x stable; 1.0 in RC as of late 2026) | You want SQL-shaped TS, small bundle, edge-friendly | 1.0 has breaking changes; pin and read the v0→v1 guide |
| **Prisma 7** | Team wants schema DSL, Studio, mature migrations | v7 is Rust-free with a new config (`prisma.config.ts`); driver adapters required |
| Raw SQL (`postgres`/`pg`) + Kysely | Heavy reporting, complex SQL | You own typing discipline |

## Auth
| Option | Pick when |
|---|---|
| **Better Auth** | Default for new TS apps: email/password, OAuth, passkeys, organizations, 2FA plugins, your own DB. Maintains Auth.js since Sept 2025; acquired by Vercel in 2026, stays open source. |
| Auth.js (NextAuth v5) | Existing projects already on it. Still receiving security fixes (four advisories patched July 2026). |
| Managed (Clerk, WorkOS, Auth0, Cognito) | Enterprise SSO/SCIM needed fast, or no one to own auth security. Data leaves your DB. |
| Roll your own | Don't. If forced, follow OWASP Authentication + Session Management cheat sheets. |

## Host
| Host | When |
|---|---|
| Coolify on a VPS | Cost control, data residency, many small apps; you own patching and backups |
| Vercel | Fastest Next.js path, preview URLs; check data residency and function limits |
| Cloudflare (Workers via OpenNext) | Global edge, cheap static; DB must be reachable (Hyperdrive) — always `wrangler whoami` first |

## Runtime
- Node 24 (LTS "Krypton", maintenance from Oct 2026, EOL Apr 2028) or Node 26 (LTS from Oct 2026, EOL Apr 2029). Node 20 is EOL (Apr 2026).
- From Node 27, one major per year (April), LTS each October.
