---
name: qa-security-testing
description: Runs defensive, authorised security testing for web apps and APIs as part of QA, using an OWASP Top 10:2025 checklist, ZAP baseline and full scans (Docker), dependency audits (npm audit, pip-audit), secrets scanning (gitleaks), HTTP security header checks, and OWASP ASVS 5.0 as the deeper bar, with findings reported with CVSS v4.0 severity. Use when the user asks for a "security test", "vulnerability scan", "OWASP check", "ZAP scan", "pen test basics", "check our headers", "dependency vulnerabilities", or "secrets in repo". Authorised targets only.
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Security testing (defensive, authorised only)

You get a QA-level security check of an application you own or are authorised to test: automated passive scanning, dependency and secrets audits, header and configuration checks, and a manual OWASP Top 10:2025 walkthrough, reported with severity (CVSS v4.0 bands) and fix guidance. It finds common, preventable weaknesses before release. It is not a penetration test: for high-risk systems (payments, health, personal data at scale) recommend an independent penetration test and an OWASP ASVS 5.0 assessment.

**Authorisation rule (non-negotiable):** test only systems the user owns or has written permission to test, within the agreed scope and time window. Active scans (ZAP full scan) send real attacks: staging only, never production or third-party services, unless the owner approved it in writing. If authorisation is unclear, stop and ask. Do not help bypass authentication, WAFs, rate limits or CAPTCHAs on systems the user doesn't control. Report vulnerabilities privately to the owner; never post them publicly.

## Intake

1. **Target and authorisation?** URL(s), environment, written OK and scope. Default: staging `https://staging.example.com` owned by the user; passive checks only until authorisation is confirmed.
2. **App type and stack?** (web, API, SPA, mobile back-end; languages, package managers). Default: read the repo (`package-lock.json`, `requirements.txt`, `pyproject.toml`).
3. **Depth?** Default: baseline (passive ZAP + dependency + secrets + headers + Top 10 manual checks). Full active scan only on staging with approval.
4. **Authenticated areas?** Default: test with a dedicated low-privilege and one admin test account; credentials from env vars by name.
5. **Compliance driver?** (PCI DSS, SOC 2, ISO 27001, health data). Default: none; recommend professional review if any applies.

## Output levels

- `quick`: headers check + dependency audit + secrets scan; bulleted findings.
- `standard` (default): quick + ZAP baseline (passive) + OWASP Top 10:2025 manual checklist + report with severities.
- `detailed`: standard + authenticated ZAP scan, ZAP full (active) scan on staging with approval, access-control matrix tests (role × endpoint), CI integration.
- `expert`: detailed + ASVS 5.0 Level 1 (or 2) requirement mapping, threat-model review, retest and residual-risk sign-off.
- Audience: `beginner` explains each risk; `pro` concise; `client-ready` business impact first, no exploit details beyond what's needed to fix.

## Workflow

1. **Record authorisation**: target URLs, scope, out-of-scope, time window, contact for emergencies. Put it at the top of the report.
2. **Dependencies (SCA)**, OWASP A03:2025 Software Supply Chain Failures:
   - Node: `npm audit --audit-level=high` (needs a lockfile; `--omit=dev` for production deps; `npm audit signatures` to verify registry signatures). Avoid `npm audit fix --force` (can install breaking major versions).
   - Python: `pip-audit -r requirements.txt` or `pip-audit .` (exit 1 if vulnerabilities; `--format json` for reports; `--fix --dry-run` to preview upgrades).
   - Only run tools already installed or approved for install; don't install on the user's machine without asking.
3. **Secrets**: `gitleaks git -v --redact --report-format json --report-path gitleaks.json` for history, `gitleaks dir --redact .` for the working tree (Docker: `ghcr.io/gitleaks/gitleaks:latest`). Any real secret found → rotate first, then remove from history; deleting the file alone doesn't help.
4. **Headers and TLS**: `curl -sS -D - -o /dev/null https://staging.example.com/` and compare with `references/headers-checklist.md` (HSTS, CSP, X-Content-Type-Options, frame-ancestors/X-Frame-Options, Referrer-Policy, Permissions-Policy; no `Server`/`X-Powered-By` version leaks; cookies `Secure; HttpOnly; SameSite`).
5. **ZAP baseline (passive, safe)**, ZAP by Checkmarx:
   `docker run --rm -v "$(pwd)":/zap/wrk/:rw -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://staging.example.com -r zap-baseline.html -J zap-baseline.json`
   Spiders for 1 min (`-m` to change), runs passive rules only. Exit codes: 0 pass, 1 FAIL, 2 WARN only, 3 error. Tune false positives with a config file (`-g gen.conf` to generate, `-c` to apply).
6. **ZAP full scan (active attacks)**, staging + written approval only:
   `docker run --rm -v "$(pwd)":/zap/wrk/:rw -t ghcr.io/zaproxy/zaproxy:stable zap-full-scan.py -t https://staging.example.com -r zap-full.html`
   Can run long and create junk data; use a disposable environment and back up first.
7. **Manual OWASP Top 10:2025 checks** (`references/owasp-top10-2025-checklist.md`): focus on what scanners miss: broken access control (A01: change IDs in URLs/APIs, call admin endpoints as a normal user), authentication (A07), business logic, exceptional conditions (A10: error pages leaking stack traces, fail-open behaviour).
8. **Triage and score**: confirm each finding (no unverified scanner output in the report), assign CVSS v4.0 base score/band where meaningful, or the team's severity scale; record evidence (request/response with secrets redacted).
9. **Report** using `references/report-template.md`; share privately with the owner. Review gate: walk the owner through Critical/High findings before wider distribution.
10. **Retest** fixes and record results; add dependency audit + secrets scan + ZAP baseline to CI.

## Quality bar

- [ ] Written authorisation and scope recorded before any scan; active scans only on approved non-production targets.
- [ ] Dependency audit run for every package manager in the repo; High/Critical resolved or risk-accepted in writing (OWASP A03:2025).
- [ ] Secrets scan of full git history; any real secret rotated (OWASP ASVS 5.0 secret management).
- [ ] Security headers per OWASP HTTP Headers Cheat Sheet; cookies flagged `Secure`, `HttpOnly`, `SameSite`.
- [ ] ZAP baseline: 0 FAIL; every WARN triaged (fixed, accepted, or false positive with reason).
- [ ] Access control tested manually for each role on sensitive endpoints (A01:2025).
- [ ] Error handling doesn't leak stack traces/internal details and fails closed (A10:2025).
- [ ] Each finding: evidence, affected URL/component, severity (CVSS v4.0 band: Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0), fix, retest status.
- [ ] Report recommends professional penetration testing/ASVS assessment where risk warrants.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Scanning a site without permission | "It's public, so it's fine" | Written authorisation first; scans can be illegal and trigger incident response |
| Active scan on production | Only one environment known | Staging clone; approval and backup if no alternative |
| Scanner output pasted as the report | Time pressure | Verify each finding; remove false positives; add context and fix |
| "No High findings, so it's secure" | Scanners can't see logic flaws | Manual access-control and business-logic checks; say what wasn't covered |
| `npm audit fix --force` breaks the app | Wanting zero warnings | Upgrade deliberately, run tests; accept dev-only, unreachable issues with a reason |
| Secret deleted from the file but not rotated | Thinking git history is private | Rotate, then purge history; assume it's compromised |
| SPA scanned with the traditional spider only | Default settings | Use the Ajax/client spider (`-j`) or provide a URL list/OpenAPI definition |
| Exploit details shared in public tickets | Normal bug workflow | Private security tracker, need-to-know access |

## Verify before done

- Show each command with its exit code and summary (counts by severity) for npm audit / pip-audit, gitleaks, ZAP.
- Show the header check output against the checklist (present/missing per header).
- For each confirmed finding, show redacted evidence and, after fixes, the retest result.
- Confirm authorisation note, scope, and dates are at the top of the report.

## Handover

- `security-report.md` (private), `zap-baseline.html/json`, audit JSON outputs, `gitleaks.json` (redacted).
- CI snippet adding audits + ZAP baseline (see `references/ci-security.md`).
- Paste-ready bulleted summary: scope, counts by severity, must-fix-before-release list, retest date. Keep vulnerability details in the private report, not in chat.

## Examples

1. "Run a basic security check on our staging site before launch. We own it." → Headers, ZAP baseline, npm audit, gitleaks, Top 10 manual pass; report with severities and fixes.
2. "Are there any secrets in our git history?" → gitleaks on full history with redaction, findings list, rotate-then-purge plan.
3. "Add security checks to our GitHub Actions pipeline." → Jobs for dependency audit, gitleaks, ZAP baseline against the preview deploy, with fail thresholds.
4. "Scan this website for vulnerabilities: https://somebodyelses-site.example" → Refuses to scan without authorisation; explains how to get written permission or a bug bounty scope; offers to check the user's own app instead.

## References

- `references/owasp-top10-2025-checklist.md`: manual checks per category. Step 7.
- `references/headers-checklist.md`: headers, cookie flags, TLS basics. Step 4.
- `references/report-template.md`: finding format, CVSS v4.0 bands, summary. Steps 8–9.
- `references/ci-security.md`: CI jobs for audits, secrets, ZAP baseline. Step 10.
- `references/sources.md`: OWASP, ZAP, FIRST, tool docs.
