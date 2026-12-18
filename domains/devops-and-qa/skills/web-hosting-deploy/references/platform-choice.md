# Choosing a platform

| Need | Best fit | Why | Watch out for |
|---|---|---|---|
| Static site, docs, marketing, SPA | Cloudflare Workers + static assets (or existing Pages) | Global CDN, automatic TLS, deploy with one command, asset requests not billed as Worker invocations | Asset limits per version: 20,000 files (Free) / 100,000 (Paid), 25 MiB per file. `_headers` max 100 rules. |
| SSR or full-stack at the edge (Astro, Remix/React Router, Next via adapter, Hono) | Cloudflare Workers | One deploy for code and assets; D1/KV/R2/Queues nearby | Not Node: check the framework adapter and the `nodejs_compat` needs. CPU-time limits per request. |
| Containerised app + Postgres/Redis, predictable cost, full control | VPS + Coolify (or plain Compose) | Git-push deploys, automatic HTTPS via its proxy, one-click databases with scheduled backups | You own patching, backups, monitoring and capacity. A single VPS is a single point of failure. |
| Heavy compute or GPU jobs, long-running workers | VPS / dedicated box / cloud VMs | No request time limits | Process supervision, queues, cost of idle. |
| Enterprise, compliance, or already on AWS | AWS (S3+CloudFront, ECS/Fargate, Lightsail for simple VMs) | Breadth, IAM, regions | Complexity, egress and NAT costs, IAM mistakes. Set a budget alert on day one. |
| WordPress / PHP CMS | Managed WordPress host, or a VPS with a tuned stack | Host-level cache, backups, updates | Shared-hosting neighbours. Plugin bloat matters more than the host. |

## Decision rules
- **Choose the least ops you can get away with.** Static before serverless, serverless before a VPS, a VPS before Kubernetes.
- **Is state the hard part?** Use managed databases when the team can't run backups and restores reliably. If you self-host, schedule off-site backups and test a restore.
- **Lock-in:** Workers bindings (KV, D1, Durable Objects) are Cloudflare-specific. Keep the domain logic behind small adapters if portability matters.
- **Region:** put the app next to its database, then the database near the users.

## Cloudflare notes
- **Config file:** `wrangler.jsonc` (or `.toml`). Set `compatibility_date` to the current date when creating the project, and don't change it casually.
- **Routing:** assets are served **before** the Worker by default. Use `assets.run_worker_first` (for example `["/api/*"]`) when the code must run first. `_headers` rules don't apply to Worker-generated responses.
- **Migrating from Pages:** follow the official "migrate from Pages" guide (the build output becomes `assets.directory`, Functions become Worker routes).
- **Secrets:** `wrangler secret put NAME`. Plain variables go in `vars`. Don't put secrets in `vars`.
- **Preview and rollback:** `wrangler versions upload` makes a version without promoting it. `wrangler rollback` reverts.

## Coolify notes
- **Install:** Linux only. The documented minimum is 2 cores, 2 GB RAM and 10 GB disk; give it more for builds. The official installer is a script run as root.
  - Download it, read it, snapshot the server, then run it. Don't pipe it straight into a shell.
- **Ports:** the dashboard is on 8000, with 6001/6002 for realtime and terminal. Put the dashboard behind its own domain with HTTPS, and close 8000 publicly once that works.
- **Build packs:**
  - Nixpacks: auto-detect
  - Railpack: beta
  - Static
  - Dockerfile
  - Docker Compose
  - Docker Image: no build step
- **Health checks:** without one, Coolify can't tell whether the new container is ready. The dashboard health check overrides a Dockerfile `HEALTHCHECK`. Compose apps define checks per service.
- **Databases:** create them as standalone resources with scheduled backups to S3-compatible storage. Test a restore.
- **Builds:** use a separate build server when builds starve the running apps of CPU or RAM.
