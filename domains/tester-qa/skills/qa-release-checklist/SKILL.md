---
name: qa-release-checklist
description: Runs a release and go-live checklist for websites, web apps and APIs. Covers pre-release gates (tests green, accessibility, performance and security checks, backups, rehearsed migrations, env vars and secrets present by name, DNS/SSL, monitoring and alerts, a tested rollback plan), go-live steps, a production smoke test, the post-release watch window, and client comms with release notes and status reports as paste-ready bulleted lists. Use when the user says "release checklist", "go-live checklist", "are we ready to launch", "deploy to production", "launch day plan", "release notes", "post-release check", or "go/no-go".
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Release and go-live checklist

You get a release run from "is it ready?" to "it's live and healthy", with a go/no-go decision based on evidence, a rehearsed rollback, a production smoke test, a watch window, and client updates written as plain bulleted lists that paste straight into chat or email. This method comes from real client releases: nothing is called "done" without proof (test output, screenshots, health checks), expensive or irreversible steps wait for an explicit approval, and every report says what was deployed, where, which version, and what still remains.

## Intake

Ask only what changes the plan; offer the default.

1. **What is being released, to where?** (app/site, environment, URL). Default: `<app> <version>` to production `https://www.example.com` from staging `https://staging.example.com`.
2. **How is it deployed?** (CI/CD pipeline, PaaS, container platform, manual). Default: the existing pipeline; no manual changes on servers.
3. **Database or data changes?** Default: assume yes if migrations exist in the diff; require a rehearsal on a production-like copy.
4. **Downtime allowed and release window?** Default: zero-downtime, low-traffic window, not on a Friday or before a holiday, with the deployer and a developer available for 2 hours after.
5. **Rollback method?** Default: redeploy previous build/image + backward-compatible migrations; restore from backup only as last resort.
6. **Who gets told, and how?** Default: client/stakeholders get a bulleted message before (window), after (done + proof), and at the end of the watch window.

## Output levels

- `quick`: the go/no-go checklist ticked with evidence links, and a deploy report.
- `standard` (default): pre-release gates, go-live runbook with timings, prod smoke test, watch window, comms messages, release notes.
- `detailed`: standard plus migration rehearsal record, rollback drill, monitoring/alert matrix, feature-flag plan, staged rollout.
- `expert`: detailed plus risk-based release strategy (canary/blue-green), SLO-based auto-rollback criteria, post-release review template.
- Audience: `beginner` explains each gate; `pro` checklist only; `client-ready` comms and release notes in plain language, no internal tooling detail.

## Workflow

1. **Freeze scope**: list what's in the release (tickets/PRs, commit range `git log <last-tag>..HEAD --oneline`). Anything else waits.
2. **Run the pre-release gates** (`references/pre-release-checklist.md`), collecting proof for each:
   - Tests: unit/integration/E2E green on the release commit (CI run link + summary line).
   - Open defects: 0 S1, S2s accepted in writing (see `qa-bug-reports-triage`).
   - Accessibility: axe 0 violations on key pages + manual checks of changed screens (`qa-accessibility-testing`).
   - Performance: k6 thresholds and Lighthouse/CWV budgets met on staging (`qa-performance-testing`).
   - Security: dependency audit and secrets scan clean or accepted; ZAP baseline 0 FAIL (`qa-security-testing`).
   - Backups: fresh backup taken **and a restore tested** (a backup never restored is a hope, not a backup).
   - Migrations: rehearsed on a production-sized copy; duration measured; backward compatible with the old code (expand → migrate → contract).
   - Config: every required env var/secret present in the target environment, checked **by name only** (e.g. `DATABASE_URL`, `STRIPE_SECRET_KEY`, `SMTP_PASSWORD`); never print values.
   - DNS/SSL: records correct, TTL lowered 24–48 h before a DNS cutover, certificate valid > 30 days and covering all hostnames (apex + www + subdomains).
   - Monitoring: uptime check, error tracking, logs, key alerts (5xx rate, latency, queue depth, disk) routed to someone awake.
   - Rollback: steps written, previous build available, and rollback rehearsed on staging.
3. **Go/no-go**: present the checklist with evidence to the decision owner. Any unchecked mandatory gate = no-go or a written, named risk acceptance. Record the decision and time.
4. **Pre-release message** to client/stakeholders (bulleted, see `references/comms-templates.md`): what, when, expected impact, who to contact.
5. **Go-live runbook** (`references/go-live-runbook.md`): announce start → enable maintenance/feature flags if planned → deploy → run migrations → warm caches → switch traffic (or DNS) → run prod smoke → announce done. Timestamp each step in the release log.
6. **Production smoke test** (10–15 min, read-only or with dedicated test accounts): home and key pages load (200, no console errors), sign-in, main journey up to a safe point (no real payments; use a live-mode test product/coupon only if agreed), forms send to a test inbox, version endpoint shows the new commit, SSL/redirects OK, analytics and error tracking receiving events. Screenshot each.
7. **Watch window** (default 2 h active, 24 h passive): compare error rate, p95 latency, sign-ins/conversions and queue depth with the previous day's same hour. Rollback triggers agreed upfront (e.g. 5xx > 1% for 5 min, checkout success down > 20%, data integrity issue).
8. **Deploy report** to the client immediately after go-live, as a plain bulleted list (never a table): what was deployed, where (environment + URL), version/commit, proof (smoke results), what remains/known issues, next update time.
9. **Close-out** after the watch window: final status message, release notes published, tag the release, update the project's memory/changelog, schedule a short review if anything went wrong.

## Quality bar

- [ ] Every mandatory gate has proof attached (CI link, report, screenshot), not just a tick.
- [ ] Backup restore tested within the last release cycle; restore time known (RTO) and data loss window known (RPO).
- [ ] Migrations rehearsed on production-like data; backward compatible; duration known.
- [ ] Required env vars/secrets verified present by name; no secret values in logs, chat or docs.
- [ ] DNS/SSL verified for every hostname; certificate expiry > 30 days.
- [ ] Monitoring and alerts verified by a test alert reaching a person.
- [ ] Rollback plan written and rehearsed; rollback triggers agreed before go-live.
- [ ] Prod smoke test executed with screenshots; no real customer transactions created.
- [ ] Client comms and release notes are plain bulleted lists with what/where/version/remaining.
- [ ] Accessibility (WCAG 2.2 AA), performance (CWV good at p75 targets) and security (OWASP Top 10:2025 baseline) gates recorded.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Release on Friday evening, nobody watching | Deadline pressure | Release window with people available for the watch window; move the date instead |
| Migration locks a big table in prod | Rehearsed on a tiny dev DB | Rehearse on production-sized copy; use online/batched migrations |
| Missing env var crashes the app after deploy | New config added in code only | Diff required env var names vs target environment before deploy; app fails fast at boot with a clear message |
| Rollback impossible because migration dropped a column | Contract step shipped with expand | Expand → migrate → contract across separate releases |
| DNS cutover takes a day | TTL still 24 h | Lower TTL 24–48 h ahead; raise it again after |
| "Deployed!" message with no proof | Habit | Deploy report with version, URL, smoke results, screenshots |
| Smoke test creates real orders/emails to customers | Testing with real data | Dedicated test accounts, test inbox, agreed safe stopping point |
| Alerts go to an unread channel | Set up once, never tested | Fire a test alert during the release; confirm a human got it |
| Status sent as a table that breaks in chat | Copied from a doc | Plain bulleted lists only for client messages |

## Verify before done

- Show the completed checklist with a proof link/screenshot for each gate.
- Show the prod smoke results (each step pass/fail + screenshot) and the version endpoint or footer showing the deployed commit.
- Show monitoring graphs or numbers for the watch window vs baseline.
- Re-read the deploy report: does it state what, where (env + URL), version/commit, proof, and what remains? Is it a plain bulleted list?

## Handover

- Completed `release-checklist.md` with evidence links and go/no-go record.
- `release-log.md` with timestamps of each go-live step.
- Deploy report and final status message (bulleted, paste-ready).
- Release notes (bulleted), tagged release, updated changelog/project memory.
- Follow-up tickets for known issues and anything deferred.

## Examples

1. "We launch the new site tomorrow. Give me a go-live checklist and run through it with me." → Pre-release gates with proof requests, go/no-go, runbook with timings, smoke test list, comms drafts.
2. "Deploy is done. Write the update for the client." → Bulleted deploy report: what, where (env + URL), version/commit, smoke test results, what remains, next update time.
3. "We have a database migration in this release. How do we make it safe?" → Rehearsal plan on a prod-sized copy, expand/contract, timing, backup + restore test, rollback steps.
4. "Write release notes for version 3.2 from these PRs, client-friendly." → Bulleted notes grouped as New, Improved, Fixed, Known issues; no internal jargon.

## References

- `references/pre-release-checklist.md`: all gates with the proof to collect. Step 2.
- `references/go-live-runbook.md`: runbook, prod smoke test, watch window, rollback triggers. Steps 5–7.
- `references/comms-templates.md`: pre-release, deploy report, final status, release notes (all bulleted). Steps 4, 8, 9.
- `references/sources.md`: standards and docs cited.
