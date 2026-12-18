---
name: monitoring-incident-response
description: Set up monitoring that pages on real user pain, and run incidents calmly from detection to a blameless postmortem. It covers uptime and synthetic checks, golden-signal metrics, logs and traces with OpenTelemetry, SLOs with error budgets and burn-rate alerts, on-call and runbooks, incident roles (commander, ops, comms), status-page updates, and postmortems. Use when the user says "set up monitoring", "alerts", "uptime check", "the site is down", "we have an outage", "incident", "on-call", "SLO", "error budget", "postmortem", "status page", or "too many alerts".
license: MIT
metadata:
  author: Fruit Labs
  domain: devops-and-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Monitoring and incident response

You get monitoring that answers "are users hurting right now?" and alerts that page only on user-visible symptoms, each linked to a runbook. Incidents follow one method: declare, assign roles, mitigate first, communicate on a clock, then write a blameless postmortem with owned actions. The standard is the Google SRE practice (golden signals, SLO burn-rate alerting, IMAG roles) scaled to a small team.

## Intake

1. **What are the critical user journeys?** For example: load the home page, log in, check out, the API call a client depends on. Default: the home page, login and the main transaction.
2. **What's already in place?** Hosting dashboards, logs, an APM, an uptime tool. Default: inventory it first and reuse it. Don't add a second tool for the same job.
3. **Who gets paged, and how?** Default: one on-call person with a backup. Pages go to a phone app, everything else goes to chat or email.
4. **Is there an availability target?** Default: propose 99.9% monthly per critical journey (about 43 minutes of budget a month) and confirm it.
5. **Is this live right now?** If there is an active incident, **skip the rest of intake** and go to the incident workflow.

## Output levels

- **quick:** external uptime checks on the critical URLs, a certificate-expiry alert, and one alert channel.
- **standard (default):** quick, plus golden-signal dashboards, 1–3 SLOs with burn-rate alerts, a runbook per page-worthy alert, and an incident checklist and template.
- **detailed:** standard, plus structured logs with request IDs, OpenTelemetry traces on the key path, synthetic journey tests, a status page, and on-call rotation docs.
- **expert:** detailed, plus error-budget policy, game days (failure drills), alert-quality review (pages per week, actionable %), and a postmortem review cadence.
- **Audience:**
  - `beginner`: what each signal means
  - `pro`: alert rules and queries
  - `client-ready`: a reliability summary and incident reports

## Workflow

### A. Monitoring

1. **Map the journeys to signals.** For each journey, pick a **SLI**, such as:
   - the ratio of good requests (status < 500 and latency < threshold) to all requests
   - the success ratio of synthetic checks
2. **External checks first.** They catch DNS, TLS, CDN and host failures that internal metrics miss.
   - Check from 2+ regions every 1–5 minutes.
   - Assert the status code **and** a content string. "200 with an error page" is a common miss.
   - Alert after 2 consecutive failures from 2 locations, to cut noise.
   - Certificate-expiry alerts at 14 and 7 days. Domain-expiry alert.
3. **The four golden signals per service** (SRE book): latency (p50, p95, p99, with failed requests separate), traffic, errors, saturation (CPU, memory, disk, connection pools, queue depth). Plus disk alerts at 80% and 90%.
4. **Logs and traces:**
   - Structured JSON logs with `request_id`, `user_id_hash` and `route`. No secrets, and no personal data beyond what policy allows.
   - Instrument the critical path with **OpenTelemetry** (SDK plus OTLP exporter) so a slow request can be followed across services.
5. **SLOs and alerts** (`references/slo-alerting.md`):
   - SLO = target × window, for example 99.9% over 30 days.
   - **Page** on fast burn: 2% of the budget in 1 h (burn rate 14.4), and 5% in 6 h (burn rate 6), each paired with a short window.
   - **Ticket** on slow burn: 10% in 3 days.
   - Alert on symptoms, not causes. High CPU alone is a dashboard item, not a page.
6. **Every page has a runbook** (`references/runbook-template.md`): what it means, the dashboards, the first 3 checks, how to mitigate, and how to escalate. An alert without a runbook isn't finished.
7. **Test the alerting.** Trigger every page alert once (a failing check, or a test rule) and confirm the phone gets it. Record the date.

### B. Incident (live)

1. **Declare it early.** Open a channel or document, set a severity (`references/incident-playbook.md`), and note the start time in UTC.
2. **Assign roles**, even if one person holds several:
   - **Incident Commander:** coordinates and decides.
   - **Ops lead:** makes changes.
   - **Comms lead:** sends updates.
   - **Scribe:** keeps the timeline.
3. **Mitigate before you diagnose.** Roll back the last deploy, fail over, scale up, disable the feature flag, block the abusive traffic. Restore service first, and find the root cause later.
4. **Communicate on a clock.**
   - SEV1: an update every 30 min, even if it says "no change".
   - Use the status page and client message templates in the playbook.
5. **Change one thing at a time,** and log each action with its time and result. Back up configs before you edit them.
6. **Resolve:** confirm recovery against the SLI or the synthetic check, not by feel. Then watch it for 30+ min.
7. **Postmortem** within 5 working days for SEV1/SEV2. It's blameless, and every action item has an owner and a due date (`debugging-root-cause` → `lesson-template.md`). Add the lesson to `MEMORY.md`.

## Quality bar

- [ ] Every critical journey has an external check that asserts its content and runs from 2+ locations.
- [ ] Certificate- and domain-expiry alerts exist.
- [ ] The golden signals are on one dashboard per service.
- [ ] SLOs are written down (SLI definition, target, window), and burn-rate alerts are paired across long and short windows.
- [ ] Paging alerts are symptom-based, and every one has a runbook link.
- [ ] Every page alert was test-fired and received, and the date is recorded.
- [ ] Logs are structured with request IDs. No secrets or excess personal data are in the logs.
- [ ] The incident playbook exists: severities, roles, comms cadence, templates.
- [ ] Postmortems are blameless, with owned and dated actions. Lessons are in `MEMORY.md`.
- [ ] Alert hygiene: under about 2 pages per on-call shift on average, and every page is actionable (Google SRE guidance on on-call load).

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| Page storm from CPU, memory and single-instance alerts | Alerting on causes | Page on SLO burn or synthetic failures. Keep cause metrics on dashboards. |
| An uptime check green while users see an error page | It only checks the status code | Assert a content string and test the real journey (login, checkout in test mode). |
| Monitoring hosted on the same box it monitors | Convenience | Run the external checks from a separate provider or region. |
| Debugging for an hour before rolling back | The urge to understand first | Mitigate first, and keep the rollback one command away. |
| Silence during an incident | Everyone fixing, nobody talking | Use a named comms role and a fixed update cadence. |
| A postmortem that blames a person | Culture | Describe systems and decisions. Ask "what made this easy to get wrong?" |
| Action items with no owner | A meeting ends | Give each item an owner and a due date, and review them in the next ops sync. |
| An alert nobody can act on | No runbook | Delete it or write the runbook. Review it after every page. |
| Logs leak tokens or personal data | Logging whole requests | Use an allow-list of fields and redact authorization headers. |

## Verify before done

- Show each check, alert and SLO with its configuration (the export or screenshot) and where it routes.
- Show proof that each page alert was **test-fired and received** (timestamp).
- Show a runbook link opening from an alert.
- For incidents: the timeline, the mitigation evidence (SLI back within target), and the postmortem with its owned actions.

## Handover

- `ops/monitoring.md`: the checks, dashboards, SLOs, alert routes and on-call.
- `ops/runbooks/*.md`: one per page alert.
- `ops/incident-playbook.md`: severities, roles, templates.
- Postmortems in `ops/postmortems/`, plus lessons in `MEMORY.md`.

## Examples

1. "Set up monitoring for our SaaS: we only find out about outages from customers." → External checks on 3 journeys, golden-signal dashboards, a 99.9% SLO with burn-rate pages, runbooks, and every alert test-fired.
2. "The site is down right now!" → The agent declares the incident, assigns roles, checks the last deploy and rolls back if it's suspect, posts status updates every 30 min, confirms recovery on the SLI, and drafts the postmortem.
3. "We get 50 alerts a night and ignore them all." → Alert audit: delete or convert cause alerts to dashboards, add SLO burn-rate pages, write runbooks, and report the drop in pages per shift.
4. "Write a blameless postmortem for yesterday's checkout outage." → Timeline from the logs, impact numbers, contributing factors, and owned actions sorted into prevent, detect and mitigate.

## References

- `references/slo-alerting.md`: SLI recipes, burn-rate math, Prometheus rule examples.
- `references/incident-playbook.md`: severities, roles, checklists, communication templates.
- `references/runbook-template.md`: the runbook skeleton.
- `references/sources.md`: the sources.
