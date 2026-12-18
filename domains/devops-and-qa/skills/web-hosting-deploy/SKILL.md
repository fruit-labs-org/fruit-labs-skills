---
name: web-hosting-deploy
description: Choose hosting and deploy websites and apps safely. It covers Cloudflare Workers static assets / Pages, a VPS with a hardened Linux box, Coolify self-hosted PaaS (apps plus standalone databases), AWS basics (account security, S3+CloudFront, Lightsail/EC2, budgets), and DNS (records, TTL, CAA, email auth, cut-over without downtime). Use when the user says "deploy my site", "host this app", "move to Cloudflare", "set up a VPS", "Coolify", "point my domain", "DNS records", "go live", "migrate hosting", "custom domain", or "which hosting should I use".
license: MIT
metadata:
  author: Fruit Labs
  domain: devops-and-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Hosting and deployment

You get a site or app running on the right kind of host for its needs. Deploys are repeatable from a command or a git push, HTTPS is automatic, DNS has been cut over with a rollback path, and secrets are kept in environment variables. The account is locked down with MFA, least privilege and budget alerts. You prove it with a live URL check, header and TLS output, and a tested rollback.

## Intake

1. **What is it?** A static site, a server-rendered or full-stack app, an API with workers, or a CMS. Default: inspect the repo (`package.json`, `Dockerfile`, `compose.yaml`, framework config).
2. **What does it need at runtime?** Database, queues, file uploads, long-running processes, WebSockets, cron. Default: infer it from the code. Every stateful need is a decision point.
3. **What are the traffic and region?** Default: low to moderate traffic, users in one region. Pick a host region near them.
4. **Where are the domain and DNS?** The registrar and the current DNS host. Default: find them with `whois` and `dig NS <domain>`. Never change the nameservers until all records are copied over.
5. **Which accounts are already in use?** Cloudflare, AWS, a VPS provider, a Coolify server. Default: use what exists, and confirm the **account identity** before any deploy (`wrangler whoami`, `aws sts get-caller-identity`).
6. **Is there email on the domain?** Default: assume yes. Preserve MX, SPF, DKIM and DMARC during any DNS move.

## Output levels

- **quick:** one deploy to a preview URL, plus the commands to repeat it.
- **standard (default):** a production deploy on a custom domain with HTTPS, environment variables and secrets, git-push or CI deploy, a rollback tested once, and a runbook in `AGENTS.md`.
- **detailed:** standard, plus preview environments per branch, health checks, a database backup schedule, uptime monitoring, and IaC or a config file committed (`wrangler.jsonc`, compose, Coolify settings export).
- **expert:** detailed, plus a multi-environment setup (staging and prod), a zero-downtime strategy, the AWS account baseline (IAM Identity Center, budgets, CloudTrail), DNS hardening (CAA, DNSSEC), and a DR runbook with RTO/RPO.
- **Audience:**
  - `beginner`: explain why each piece exists
  - `pro`: config and commands
  - `client-ready`: a deploy report as a bulleted list (what, where, version, what's next)

## Workflow

1. **Pick the platform** with `references/platform-choice.md`:
   - Static or JAMstack, or SSR at the edge → **Cloudflare Workers with static assets** (Cloudflare now points new projects there; Pages still works).
   - A containerised app plus a database on your own box → **a VPS with Coolify**, or plain Docker Compose.
   - Needs AWS services or compliance → **AWS** (S3+CloudFront for static, Lightsail or ECS/EC2 for apps).
2. **Confirm the identity before you touch anything:** `wrangler whoami`, `aws sts get-caller-identity`, `ssh vps hostname`. A deploy to the wrong account is the most expensive typo.
3. **Make the build reproducible:**
   - Pin the runtime (`.nvmrc`, `engines`, `python-version`).
   - Commit the lockfile.
   - `npm ci && npm run build` must pass from a clean clone.
   - Secrets are read from env vars only (`DATABASE_URL`, `STRIPE_SECRET_KEY`). Never commit `.env`.
4. **Deploy to a preview first:**
   - **Cloudflare:** `wrangler.jsonc` with `"assets": {"directory": "./dist"}` and a current `compatibility_date`. Add `"not_found_handling": "single-page-application"` for SPAs. Run `npx wrangler deploy`. Use `wrangler versions upload` for preview versions. Secrets go in `wrangler secret put NAME`.
   - **Coolify:** create the app from git with Nixpacks, Railpack, Dockerfile, Compose or Static. Set the port, the env vars (flag build-time vs runtime), and a **health check** (path and port). Create databases as **standalone database resources**, not inside the app's compose file, so they get their own backups and lifecycle.
   - **VPS without a PaaS:** Docker Compose behind Caddy or Traefik for automatic HTTPS. Use a systemd unit or `restart: unless-stopped`. See `references/vps-baseline.md`.
   - **AWS static:** a private S3 bucket with CloudFront Origin Access Control, an ACM certificate in **us-east-1** for CloudFront, and a cache invalidation on deploy.
5. **Smoke-test the preview:**
   - `curl -sI <url>` returns 200 with the right headers.
   - The key pages render, with no console errors.
   - The API health endpoint returns OK.
   - Forms and payments work in test mode.
6. **DNS cut-over** (`references/dns.md`):
   - Lower the TTL to 300 s at least one old TTL ahead.
   - Copy every record, including MX, TXT, SPF, DKIM, DMARC and verification records.
   - Add the custom domain on the platform and wait for the certificate.
   - Switch the record, or the nameservers.
   - Verify with `dig +short @1.1.1.1` and `@8.8.8.8`.
   - Keep the old host running until traffic has drained (24–48 h).
7. **Test the rollback once:**
   - Cloudflare: `wrangler rollback`, or deploy a previous version.
   - Coolify: redeploy the previous commit or image.
   - VPS: re-tag the previous image.
   - Time it and write it down.
8. **Lock down the account** (`references/aws-and-accounts.md`):
   - MFA on root and owner accounts.
   - Least-privilege API tokens, scoped to one zone or account. Use CI tokens, not personal ones.
   - Budget and billing alerts.
9. **Write the runbook** in `AGENTS.md`: where it runs, how to deploy, how to roll back, the env var names, the DNS host, and who owns the accounts. Report the deploy as a plain bulleted list.

## Quality bar

- [ ] The account identity was confirmed before the deploy, and the output is shown.
- [ ] A clean-clone build passes. The runtime and lockfile are pinned.
- [ ] There are no secrets in the repo or the build logs. Env var names are documented, and values live only in the platform's secret store.
- [ ] HTTPS is automatic and HTTP redirects with a 301. The certificate auto-renews.
- [ ] A health check is configured (Coolify/VPS) and returns 200 on the live host.
- [ ] Before the DNS change, the old records were exported. MX, SPF, DKIM and DMARC still resolve after the change.
- [ ] Rollback was tested once, and its time is recorded.
- [ ] Databases are backed up off the server on a schedule, and one restore was tested.
- [ ] The account has MFA. Tokens are scoped. A budget alert exists (AWS) or usage alerts are set.
- [ ] VPS: key-only SSH, firewall default-deny, unattended security updates (`references/vps-baseline.md`).
- [ ] The runbook is in `AGENTS.md`, and the deploy report is a bulleted list.

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| Deployed to the wrong Cloudflare or AWS account | Several logins on one machine | Run `wrangler whoami` / `aws sts get-caller-identity` first, every time. Pin `account_id` in config. |
| Email broke after moving nameservers | Only the A and CNAME records were copied | Export the full zone first and diff it after the move (`dig MX/TXT`). |
| A "DNS doesn't update" panic | A high TTL or resolver cache | Lower the TTL a day ahead. Check several public resolvers. |
| CloudFront certificate not selectable | ACM certificate in the wrong region | Request it in us-east-1 for CloudFront. |
| A Coolify app shows "unhealthy" or the old version stays live | No health check, the wrong port, or the dashboard check overrides the Dockerfile `HEALTHCHECK` | Set the port and health path explicitly. The check command must exist in the image (`curl`/`wget`). |
| The database lives inside the app's compose stack and is lost on redeploy | Volumes tied to the app lifecycle | Use a standalone database resource (or a separate compose project) with scheduled off-site backups. |
| An SPA's deep links give 404 on Workers | Default asset handling | `"not_found_handling": "single-page-application"`. |
| `curl … \| bash` installer run blind on a production box | Copy-paste from docs | Download it, read it, then run it. Snapshot the VPS first. |
| VPS hacked through an exposed DB or admin port | Docker publishes ports past ufw rules | Bind internal services to `127.0.0.1` or a private network. Check with `ss -tlnp` and an external port scan. |
| Surprise cloud bill | No budget, a forgotten instance, NAT gateway or egress | Set a budget alert on day one, tag resources, and do a monthly review. |

## Verify before done

```bash
curl -sI https://<domain> | head -n 20            # 200, HSTS, no X-Powered-By
curl -sI http://<domain> | grep -i location        # 301 to https
dig +short <domain> @1.1.1.1; dig +short MX <domain> @8.8.8.8
openssl s_client -connect <domain>:443 -servername <domain> </dev/null 2>/dev/null | openssl x509 -noout -issuer -enddate
curl -fsS https://<domain>/health                  # or the app's health path
```
Show the rollback test: the command, the time taken, and the version served before and after.

## Handover

- Config committed: `wrangler.jsonc`, `compose.yaml`, `Dockerfile`, or the Coolify settings notes, plus `.env.example` with names only.
- The `AGENTS.md` deploy and rollback runbook, and the exported DNS zone file (before and after).
- The deploy report as a bulleted list: what, where (environment and URL), the version or commit, and the follow-ups.

## Examples

1. "Deploy this Astro site to Cloudflare on my domain." → `wrangler.jsonc` with static assets, a preview deploy, the custom domain, DNS checks, and a rollback test. Reported as a bulleted list.
2. "Set up a VPS with Coolify and deploy our Next.js app with Postgres." → A hardened VPS, the reviewed Coolify install, the app from git with a health check, Postgres as a standalone resource with off-site backups, and a domain with HTTPS.
3. "Move our domain DNS to Cloudflare without breaking email." → Zone export, full record copy, TTL plan, nameserver switch, and MX/SPF/DKIM/DMARC verification.
4. "Host a static site on AWS properly." → Private S3 plus CloudFront with OAC, an ACM certificate in us-east-1, an invalidation in deploy, a budget alert, and the root-MFA checklist.

## References

- `references/platform-choice.md`: a decision guide with trade-offs and limits.
- `references/dns.md`: records, TTL plan, cut-over, email auth, CAA, DNSSEC.
- `references/vps-baseline.md`: Linux hardening, Docker networking, Coolify notes.
- `references/aws-and-accounts.md`: AWS account baseline, static hosting, cost guardrails, Cloudflare token scopes.
- `references/sources.md`: the sources.
