---
name: site-maintenance-retainer
description: Designs and runs a website or web-app maintenance retainer - scope tiers defined by hours and response-time SLAs (no pricing), a monthly checklist (updates, backups with a real restore test, uptime, security patches, SSL expiry, Core Web Vitals, broken links, dependency audit), an incident process, a change-request boundary and a client-ready monthly report. Use when the user asks for a "maintenance plan", "care plan", "support retainer", "monthly website maintenance", "SLA for my client", "what should I check every month", a "monthly report" for a client site, or needs to handle a site outage under a support agreement.
license: MIT
metadata:
  author: Fruit Labs
  domain: support-and-ops
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Website maintenance retainer

You get a retainer the client can understand and you can deliver every month without surprises: a tier sheet with hours and response targets, a written boundary between maintenance and new work, a repeatable monthly checklist with evidence, an incident runbook, and a one-page monthly report. The work meets Core Web Vitals "good" at p75 (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1), OWASP Top 10 hygiene for patching and headers, the 3-2-1 backup rule with a tested restore, and WCAG 2.2 AA regressions checked on key pages.

## Intake

| # | Question | Default if "you decide" |
|---|---|---|
| 1 | What is maintained: CMS (WordPress, Shopify, Webflow), custom app (Next.js, Laravel...), static site? How many sites/environments? | One production + one staging per site |
| 2 | Who hosts it and who holds the accounts (host, DNS, registrar, CMS admin)? | Client owns every account; you get a named admin user, never shared logins |
| 3 | Business hours and time zone for support; is out-of-hours cover needed? | Business hours, client's time zone; P1 out-of-hours only on the top tier |
| 4 | How much change work per month is expected beyond upkeep? | Small changes from the tier's hours; anything > 4 h becomes a change request |
| 5 | Data sensitivity: shop, logins, personal data, payments? | Personal data → monthly access review and backup encryption required |
| 6 | Report format and day: PDF/email/doc, which date? | Markdown/doc report on the 5th working day of the month |

## Output levels

- **quick**: run `scripts/site_health_check.sh <url>` + list overdue updates; 10-line status note.
- **standard** (default): tier sheet + boundary text + monthly checklist executed with evidence + monthly report.
- **detailed**: + incident runbook, uptime/alert setup, backup restore drill log, dependency audit with fix plan, CWV trend from field data.
- **expert**: + quarterly security review (headers, accounts, plugins/packages end-of-life), DR rehearsal with measured RTO/RPO, SLA attainment stats, roadmap of tech debt.
- Audience: `beginner` (explain every check), `pro` (checklist + commands), `client-ready` (report and tier sheet in plain language, no jargon, no raw logs).

## Workflow

1. **Onboard once** (`references/onboarding-and-tiers.md`): inventory (stack, versions, hosting, DNS, plugins/packages, integrations, cron jobs), access list (who has what), baseline report (health check, Lighthouse, PageSpeed field data, backup status), and fix any "red" items as a separate quoted project, not inside the retainer.
2. **Agree the tier and boundary in writing.** Tiers are defined by included hours, response targets and coverage hours, never by price in this skill. Use the boundary text in the reference: upkeep vs small change vs change request (new page types, new integrations, redesigns, anything > 4 h → separate estimate and approval).
3. **Monthly checklist** (run on staging first, then production; capture evidence for each line):
   1. Backups: confirm last N successful runs, off-site copy present, **restore one backup to staging** (quarterly minimum, monthly for shops) and note time taken.
   2. Updates: core/framework, themes/plugins/packages, server runtime (PHP/Node) support status. Update staging → smoke test → production with a fresh backup taken right before.
   3. Security: `npm audit --omit=dev` / `composer audit` / `pip-audit` / WordPress plugin vulnerability feed; admin users review (remove leavers); 2FA on admin accounts; failed-login and WAF logs skim.
   4. TLS and domain: `site_health_check.sh` (cert days left, redirect, headers); domain and certificate renewal dates; mail DNS if in scope (see `domain-dns-email-setup`).
   5. Uptime: monitor (1–5 min interval, multi-region) month stats and incidents.
   6. Performance: PageSpeed Insights / CrUX field data for top 5 URLs (LCP, INP, CLS at p75); Lighthouse lab run for regressions.
   7. Content integrity: broken links (`npx linkinator https://<site> --recurse`, which only crawls same-origin pages, or a crawler), forms submit and arrive, checkout test order on staging/sandbox, 404 log review.
   8. Accessibility spot check on 3 key templates (`npx @axe-core/cli <url>`), no new violations.
   9. SEO basics: Search Console coverage errors, sitemap reachable, robots not blocking.
   10. Record hours used per task in the time log.
4. **Incidents** (`references/incident-process.md`): classify P1–P4, acknowledge within the tier's target, mitigate first (rollback, restore, maintenance page), communicate on a fixed cadence, post-incident note within 2 working days.
5. **Change requests**: when a request crosses the boundary, reply with the CR template (scope, estimate in hours, risks, when) and wait for written approval before starting.
6. **Monthly report** from `references/monthly-report-template.md`: what was done, evidence, metrics vs last month, incidents, hours used/remaining, recommendations (max 3), next month's plan.
7. **Update the client's runbook** (accounts, backup locations, restore steps, contacts) whenever something changes.

## Quality bar

- [ ] Every account used is a named user with 2FA; no shared passwords in email or chat
- [ ] Backups: daily (or per-change) with ≥ 30 days retention, one copy off the hosting account, encrypted if personal data (3-2-1 rule); a restore tested within the last quarter with time recorded
- [ ] No component with a known critical/high CVE left unpatched > 14 days without a written reason (OWASP A06 Vulnerable and Outdated Components)
- [ ] Runtime versions inside vendor support (PHP, Node.js LTS, framework major)
- [ ] TLS cert > 20 days left and renewal automated; `http://` → `https://`; HSTS present
- [ ] Security headers present: HSTS, CSP (or a documented plan), `X-Content-Type-Options`, `Referrer-Policy`, frame-ancestors
- [ ] Core Web Vitals p75 field data "good" on top URLs, or a remediation item in the report
- [ ] 0 broken internal links; forms and checkout tested this month
- [ ] Uptime and response targets met, or the miss is explained in the report
- [ ] Report delivered on the agreed day with hours used and evidence

## Common mistakes

- **Backups that were never restored.** The archive is empty, partial, or the DB dump is from the wrong database. Fix: monthly/quarterly restore to staging and log the time.
- **Updating production directly.** A plugin update white-screens the shop on a Friday. Fix: staging first, backup immediately before, update in a low-traffic window, rollback path written.
- **"Unlimited small changes."** Scope creep eats the retainer. Fix: written boundary + hour budget + CR template; say it kindly, every time.
- **Lab score as the KPI.** Lighthouse 100 on a fast laptop while real users see INP of 400 ms. Fix: report CrUX/PageSpeed field data at p75; use lab only to debug.
- **Uptime monitor only on the homepage.** Checkout API is down and nobody knows. Fix: monitor key transactions (login, cart, API health endpoint) and certificate expiry.
- **Agency holds the domain or hosting in its own account.** The client is locked in or loses the site if the agency disappears. Fix: client-owned accounts, agency as a named delegate.
- **Silent hours overrun.** Fix: alert the client at 75 % of the monthly hours.
- **Auto-updates everywhere.** Major versions break things unattended. Fix: auto-apply security/minor updates only where the stack supports safe rollback; majors are scheduled.

## Verify before done

1. `scripts/site_health_check.sh https://<site>` output pasted into the report: 0 FAIL, WARNs explained.
2. Restore evidence: backup ID/date restored, where, duration, smoke test result.
3. Audit output (`npm audit`/`composer audit`/plugin scanner) before and after updates.
4. PageSpeed Insights field data screenshot or values for the top URLs with date.
5. Link checker summary (0 broken internal links) and form/checkout test confirmation.
6. Hours log adds up to the number in the report; recommendations are concrete and ≤ 3.

## Handover

- Tier sheet and boundary text (`references/onboarding-and-tiers.md`) agreed in writing
- Client runbook: account owners, backup locations, restore steps, DNS/registrar, contacts, escalation
- Monthly report (Markdown/PDF) with evidence appendix
- Incident log and post-incident notes
- Change-request log (approved, declined, pending)

## Examples

1. "Create a maintenance plan with three support tiers I can offer my WordPress clients." → tier sheet with hours, response targets, coverage, inclusions/exclusions, boundary text, onboarding checklist.
2. "Do this month's maintenance on https://shop.example and write the client report." → checklist executed with evidence, updates via staging, restore test, report with metrics and 3 recommendations.
3. "The client site is down and they're on our Priority plan - what do we do?" → P1 runbook: acknowledge, triage (DNS/TLS/host/app), mitigate (rollback/restore), updates every 30 min, post-incident note.
4. "The client wants a new booking feature - is that covered by the retainer?" → boundary check, CR draft with estimate in hours and approval request.

## References

- `references/onboarding-and-tiers.md`: tier sheet template (hours, SLAs), boundary text, onboarding inventory. Read when setting up a retainer.
- `references/incident-process.md`: severity matrix, comms templates, post-incident note. Read during any outage.
- `references/monthly-report-template.md`: copy-ready monthly report. Read at month end.
- `references/sources.md`: standards and official pages cited.
- `scripts/site_health_check.sh`: read-only HTTPS/redirect/cert/header/robots check, Markdown output. `site_health_check.sh https://site [...]`.
