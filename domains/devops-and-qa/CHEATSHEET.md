# DevOps & QA cheatsheet

## Always
- **Back up before you change anything.** Make a numbered copy (`file.001`) or a commit. Never overwrite the only good version.
- **Confirm identity before deploying:** `wrangler whoami`, `aws sts get-caller-identity`, `ssh host hostname`.
- **Nothing is done without proof on the real artifact:** a frame, the live URL, the job log, or a restore.
- **Write the lesson** into the project `MEMORY.md`: symptom, cause, fix, and how to spot it.
- **Ask before** a reboot, a prune, a delete or a DNS/NS change on anything shared or in production.

## Debugging
- Reproduce first, with one command and the smallest input. Intermittent bugs need 20+ clean runs before you call them fixed.
- Read the **first** error: `grep -n -m1 -iE 'error|fatal|exception' log`.
- Change one variable per run. `git bisect run ./t.sh`: exit 0 = good, 125 = skip, 1–127 = bad.
- Fix where the cause lives. No `|| true`, no swallowed exceptions, no retry-until-green.
- zsh doesn't word-split `$var`. Use arrays: `a=(-x 1); cmd "${a[@]}"`.

## Windows remote boxes
- An SSH session may not see the **User** PATH. Put tools on the **Machine** PATH, then `Restart-Service sshd`.
- `.ps1` blocked over SSH: call the `.exe`, or `powershell -ExecutionPolicy Bypass -File x.ps1` for one process only.
- DISM `0x8000ffff`: check for a pending reboot first (the CBS `RebootPending` key).
- WSL: `/etc/wsl.conf` `[boot] systemd=true`, then `wsl --shutdown` and wait about 8 s.
- `.wslconfig` `[general] instanceIdleTimeout=-1` if idle shutdown kills workloads.

## Remote Docker
- `docker context create box --docker host=ssh://box`, then `docker --context box …`.
- Never expose `tcp://…:2375`. The `docker` group is root-equivalent.
- Bind mounts and published ports resolve **on the remote**.

## Speed (Core Web Vitals, p75 field data)
- LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1. CrUX lags about 28 days. Report the median of 3 Lighthouse runs.
- **LCP:** never lazy-load the hero image. `fetchpriority="high"`, AVIF/WebP, a cache and a CDN.
- **INP:** split long tasks over 50 ms, cut third-party scripts, yield after the visual update.
- **CLS:** width and height on media, reserved slots, metric-matched font fallbacks.

## Security
- HSTS: stage max-age 300 → 1 week → 1 month → 2 years. Use `includeSubDomains` only after auditing subdomains. Preload only with sign-off.
- Headers:
  - `nosniff`
  - `Referrer-Policy: strict-origin-when-cross-origin`
  - `Permissions-Policy`
  - `frame-ancestors` / `X-Frame-Options: DENY`
  - CSP in report-only first
  - remove `X-Powered-By`
- Certificate lifetimes are shrinking (Let's Encrypt: 64 days in 2027, 45 days in 2028). Use ARI-capable auto-renew and alert at 14 and 7 days.
- Add a CAA record for the CA you use.
- Hacked site:
  - contain and keep evidence
  - find the entry point
  - replace the code, don't patch it
  - rotate every credential
  - fix the whole site, then request a Google review
- Backups: 3-2-1, with one copy off-site and versioned. A backup that has never been restored doesn't count.

## Hosting & DNS
- Static or edge → Workers static assets. Containers plus a database → VPS + Coolify. AWS → S3 + CloudFront with OAC, ACM certificate in us-east-1.
- Coolify: set a health check, and create databases as standalone resources with off-site backups.
- VPS: key-only SSH, ufw default deny, unattended upgrades. Docker-published ports bypass ufw, so bind internal ports to 127.0.0.1.
- DNS move:
  - export the zone
  - lower the TTL one old-TTL ahead
  - copy MX, SPF, DKIM and DMARC
  - switch
  - `dig @1.1.1.1` and `@8.8.8.8`
  - keep the old host up for 48 h
- DNSSEC: remove the DS record at the registrar before you change DNS providers.

## Monitoring & incidents
- External checks from 2+ regions that assert content, not just a 200.
- Page on symptoms or SLO burn. 99.9% SLO: page at 14.4× (1 h / 5 m) and 6× (6 h / 30 m), ticket at 1× (3 d / 6 h).
- Every page has a runbook. Test-fire every alert.
- Incident: declare → IC, ops lead, comms lead → **mitigate first** (rollback) → updates every 30 min on SEV1 → blameless postmortem within 5 days with owned actions.

## CI/CD
- `permissions: {}` at the top of the workflow. Pin actions to full SHAs. Turn on Dependabot for `github-actions`.
- No `pull_request_target` with a checkout of the PR code. Untrusted `${{ }}` values go through `env:`.
- Use OIDC instead of cloud keys. Use environment secrets plus required reviewers for production.
- Build once and promote the same artifact. Smoke-test after deploy. Test rollback once.
- DORA (2025): deployment frequency, lead time, change failure rate, recovery time, rework rate.
