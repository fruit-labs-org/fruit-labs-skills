# Sources (checked 2026-12-18)

- Cloudflare Workers static assets (config, `not_found_handling`, `run_worker_first`): https://developers.cloudflare.com/workers/static-assets/
- Cloudflare: migrate from Pages to Workers: https://developers.cloudflare.com/workers/static-assets/migrate-from-pages/
- Cloudflare: Workers vs Pages compatibility matrix: https://developers.cloudflare.com/workers/static-assets/compatibility-matrix/
- Cloudflare: static assets `_headers` (100 rules, not applied to Worker responses): https://developers.cloudflare.com/workers/static-assets/headers/
- Cloudflare Workers limits (static assets 20,000/100,000 files, 25 MiB per file): https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare blog: full-stack on Workers: https://blog.cloudflare.com/full-stack-development-on-cloudflare-workers/
- Coolify installation (requirements, ports, root installer): https://coolify.io/docs/get-started/installation
- Coolify build packs: https://coolify.io/docs/applications/build-packs/overview
- Coolify health checks: https://coolify.io/docs/applications/configuration/health-checks
- Coolify build and deployment model: https://coolify.io/docs/core/build-deployment-model
- Docker Engine on Ubuntu: https://docs.docker.com/engine/install/ubuntu/
- Docker post-install (docker group is root-equivalent): https://docs.docker.com/engine/install/linux-postinstall/
- AWS root user best practices: https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html
- AWS admin security best practices: https://docs.aws.amazon.com/signin/latest/userguide/best-practices-admin.html
- AWS IAM security best practices: https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
- AWS Well-Architected SEC01-BP02, secure the root user (Security Pillar; AWS marks this copy as historical; checked 2026-12-23): https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_securely_operate_aws_account.html
- Let's Encrypt CAA: https://letsencrypt.org/docs/caa/ and RFC 8659: https://datatracker.ietf.org/doc/html/rfc8659

## Not independently verified in this pass (search budget ran out)
- Traefik as Coolify's default proxy (Caddy optional): widely documented in Coolify's UI and docs, but not re-checked today.
- The CloudFront ACM us-east-1 requirement, OAC, AWS Budgets and Cost Anomaly Detection: long-standing AWS behaviour, not re-fetched today.
- Docker published ports bypassing ufw: long-standing behaviour documented in Docker's packet-filtering docs, not re-fetched today.
- Mailbox-provider bulk-sender rules (SPF/DKIM/DMARC): stated generally, without specific thresholds.
- The DNSSEC provider-move procedure: standard practice. Check your DNS host's guide.
