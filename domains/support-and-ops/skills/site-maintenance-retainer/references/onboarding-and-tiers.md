# Onboarding, tiers and the scope boundary

## Tier sheet template (no prices: add commercial terms separately)

| | Essential | Standard | Priority |
|---|---|---|---|
| Included hours / month | 2 h | 5 h | 12 h |
| Unused hours | expire | roll over 1 month | roll over 1 month |
| Coverage | business hours | business hours | business hours + P1 out-of-hours |
| P1 (site down / data at risk) first response | 4 business h | 2 business h | 1 h, 24×7 |
| P2 (key feature broken) first response | 1 business day | 4 business h | 2 business h |
| P3/P4 (minor, requests) | 3 business days | 2 business days | 1 business day |
| Updates | monthly | fortnightly + urgent security | weekly + urgent security within 24 h |
| Backups | daily, 30 days | daily, 60 days, off-site | daily + pre-change, 90 days, off-site, encrypted |
| Restore test | quarterly | quarterly | monthly |
| Uptime monitoring | 5 min, homepage | 1–5 min, key pages | 1 min, key transactions + cert |
| Performance review | quarterly | monthly field data | monthly + fix plan |
| Report | short monthly | full monthly | full monthly + quarterly review call |

Response = a human acknowledges and starts work. Resolution times are targets, not guarantees, unless the contract says otherwise. Adjust numbers to what you can actually staff; an SLA you miss is worse than a modest one you keep.

## Boundary text (paste into the agreement)
**Included (upkeep):** keeping the site secure, backed up, updated and online as it is today; fixing faults in existing features; small content edits that fit in the monthly hours.
**Small change (uses hours):** an edit to an existing page, template, or setting, under 4 hours, with no new integration.
**Change request (separate estimate and approval):** new pages types or templates, new integrations or plugins, redesigns, migrations, anything over 4 hours, anything that changes how data is collected or stored.
**Not included:** content writing, ad campaigns, third-party outages outside our control (we coordinate, hours apply), faults caused by changes made by others without notice.

## Change request template
```
CR-<n>: <title>
Requested by / date:
What and why (1–3 lines):
Out of scope for the retainer because: <new feature | > 4 h | new integration>
Estimate: <hours range>  | Earliest start: <date> | Risks: <...>
Approval: reply "approved CR-<n>" to proceed.
```

## Onboarding inventory
- [ ] Stack and versions (CMS/framework, runtime, DB), hosting plan, CDN/WAF
- [ ] Domain registrar, DNS host, mail provider, certificate source and renewal method
- [ ] Plugins/packages list with versions and last update; abandoned ones flagged
- [ ] Integrations: payments, CRM, analytics, forms, cron jobs, webhooks
- [ ] Environments: production, staging (create one if missing), deploy method
- [ ] Backups: what, where, how often, retention, last successful restore
- [ ] Accounts: named users, 2FA status, leavers removed, owner of each account (client)
- [ ] Baseline: `site_health_check.sh`, Lighthouse, PageSpeed field data, link check, axe check
- [ ] Monitoring and alert recipients set
- [ ] Runbook written and shared
