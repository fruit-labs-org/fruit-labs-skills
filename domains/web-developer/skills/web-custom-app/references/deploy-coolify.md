# Deploying on Coolify (self-hosted)

## Gate
- Demo on localhost (or staging) first; deploy to production only after the user approves.

## 1. Database as a standalone resource
- Project → Environment → **+ New → Database → PostgreSQL** (pick the 18 image). Not a service inside the app's docker compose: standalone resources get their own lifecycle, backup tab and survive app redeploys.
- Leave "Make it publicly available" **off**. The app reaches it on the internal Docker network via the internal URL Coolify shows. For admin access use an SSH tunnel.
- Same pattern for Redis if needed.

## 2. App resource
- **+ New → Application → Git repo**. Build pack: Nixpacks, or Dockerfile with Next.js `output: "standalone"`.
- Env vars: `DATABASE_URL`, `BETTER_AUTH_SECRET` (or `AUTH_SECRET`), `BETTER_AUTH_URL`, `SMTP_*`, `S3_*`. Mark build-time vs runtime correctly (`NEXT_PUBLIC_*` are build-time and public).
- Pre-deployment command: `npx drizzle-kit migrate` / `npx prisma migrate deploy`.
- Health check path `/api/health` (returns 200 after a `select 1`).
- Staging and production are separate environments with separate DBs.

## 3. Domain and SSL
- Set the domain as `https://app.example.com` in the app's Domains field; Coolify's proxy (Traefik/Caddy) issues Let's Encrypt certificates. DNS A/AAAA must point at the server first.
- Every domain and subdomain gets SSL, including staging and `www`. Redirect `www` ↔ apex one way.
- Add HSTS only after HTTPS works everywhere (start `max-age=300`, then 1 year).

## 4. Backups
- DB resource → **Backups** tab: cron `0 3 * * *`, enable **Save to S3** (add the S3-compatible storage under S3 Storages first), set local and S3 retention.
- These are `pg_dump` snapshots (not PITR). For PITR, set up WAL archiving (e.g. pgBackRest/WAL-G) separately — expert level.
- Confirm the schedule persisted after saving (a past bug lost settings on refresh).
- **Restore test** before go-live: Import Backup into a new scratch Postgres resource, run row counts on key tables, record time taken in the runbook.
- Files/uploads: store in S3-compatible object storage, not container disk.

## 5. Deploy report (bulleted, never a table)
```
- What: <app> v1.4.0 — invitations, audit log, fix for CSV export
- Where: production, https://app.example.com (staging: https://staging.app.example.com)
- Version: commit abc1234 (tag v1.4.0)
- Migrations: 0012_add_invitations applied
- Checks: health 200, SSL valid, E2E passed on staging
- Still to do: enable 2FA for admins; DNS for docs subdomain pending
```

## Cloudflare variant
- `wrangler whoami` → confirm the account name/ID matches the project in `AGENTS.md` before `wrangler deploy`. Multiple logins on one machine are common.
