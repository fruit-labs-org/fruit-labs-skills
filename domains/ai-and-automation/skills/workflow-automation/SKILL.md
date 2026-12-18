---
name: workflow-automation
description: Designs and builds reliable business automations that connect forms, spreadsheets, email, invoices, CRMs and webhooks using n8n, Make, Zapier or a small script. Covers choosing the right tool, triggers, retries with backoff, idempotency and dedupe, error alerts, secrets handling, rate limits, logging and handover runbooks. Use when the user says "automate this", "when a form is submitted send…", "sync Google Sheets with…", "auto-send invoices", "Zapier/Make/n8n workflow", "connect app A to app B", or when an existing automation duplicates, drops or silently fails.
license: MIT
metadata:
  author: Fruit Labs
  domain: ai-and-automation
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Workflow automation (n8n, Make, Zapier, scripts)

You deliver automations that run unattended. Each one has a clear trigger, safe retries, no duplicates, an alert to a human when it fails, secrets out of plain sight, and a one-page runbook so someone else can fix it at 2 a.m. The standard: every run is traceable, and every failure is either retried automatically or lands in front of a named person within minutes.

## Intake

1. **What starts it and what must happen?** Write it as "When `<trigger>`, do `<steps>`, so that `<outcome>`." Default: if unclear, map the current manual process step by step first.
2. **Volume and timing?** Runs per day, peak burst, and how fast it must react. Default: under 1,000 runs/day, with minutes of latency acceptable.
3. **Which tool, or existing accounts?** Default: whatever the client already pays for. If none, use the decision guide below.
4. **Data sensitivity?** Personal data, payments or health. Default: personal data is present. Minimise fields and keep logs redacted.
5. **Who gets the failure alerts?** Default: one named owner + a shared channel or email, during business hours.
6. **Hosting constraints (n8n self-host)?** Default: managed cloud of the chosen tool unless data residency or volume says otherwise.

## Output levels

- **quick**: one working flow in the chosen tool with an error alert, plus a screenshot/export and a 10-line README.
- **standard** (default): quick + idempotency/dedupe, retries with backoff, secrets in the credential store, test data run, and runbook.
- **detailed**: standard + flow diagram, run log sheet/table, replay procedure, rate-limit handling, and monitoring of "no runs in X hours".
- **expert**: detailed + version-controlled exports, staging vs production environments, load test at 3× peak, data-retention policy, and a migration plan between tools.

Audience switch:
- **beginner**: explain triggers, steps and why retries can duplicate, with screenshots.
- **pro**: exported JSON, node and module settings, the error matrix.
- **client-ready**: a diagram, what happens on failure and who is told, monthly operations cost drivers (no prices; point to the vendor pricing pages), and a sign-off.

## Workflow

1. **Map the process.** List trigger, inputs, each step, the system of record for each field, and the outputs. Mark which steps have side effects (send email, create invoice, charge). Those need idempotency.
2. **Pick the tool** (`references/tool-choice.md`):
   - **Zapier:** simplest linear flows on popular apps, for non-technical owners.
   - **Make:** visual branching, iterators and data mapping, with granular error handlers.
   - **n8n:** self-host or code-heavy flows, data residency, high volume, or custom HTTP/JS.
   - **Script (Python/Node + cron/queue):** strict logic, tests, or volume the no-code tools can't run reliably.
3. **Design the trigger.** Prefer webhooks (instant) over polling. For polling, store a cursor (last ID or updated_at) rather than "new rows". Verify webhook signatures where the source signs them.
4. **Idempotency and dedupe.** Derive a key per business event, e.g. `form_submission_id`, `invoice_number`, `sha256(email + date + form)`. Before any side effect, check a dedupe store (data store, sheet column or DB table with a unique constraint). Write the key *before* or atomically with the side effect, and pass idempotency keys to APIs that support them.
5. **Retries.**
   - Retry transient errors only: timeouts, 429, 5xx.
   - Use exponential backoff with jitter and honour `Retry-After` on 429.
   - Never auto-retry 4xx validation errors. Route them to a human queue.
   - Tool settings: n8n node *Retry On Fail* + *On Error* (Stop Workflow / Continue / Continue using error output); Make *Retry* handler (stores incomplete executions); Zapier *Autoreplay* (paid plans).
6. **Error alerts.**
   - **n8n:** a dedicated error workflow starting with **Error Trigger**, set in each workflow's settings. Use **Stop And Error** to fail deliberately on business-rule violations.
   - **Make:** error handler routes, with incomplete executions enabled.
   - **Zapier:** error notifications plus custom error paths where available.
   - Every alert includes the flow name, step, error, record key and a link to the execution.
7. **Secrets.**
   - Use the tool's credential store only, never keys pasted into URLs, code nodes or sheet cells.
   - Self-hosted n8n: set `N8N_ENCRYPTION_KEY`, back it up separately, and keep it identical on all main, worker and webhook processes.
   - Scripts: env vars (`SMTP_PASSWORD`, `SHEETS_SERVICE_ACCOUNT_JSON` path, `CRM_API_TOKEN`).
   - Use one credential per environment and least-privilege scopes.
8. **Rate limits and batching.** Find each API's published limits. Throttle below them, batch writes (e.g. append many rows in one call), and spread scheduled jobs off the hour.
9. **Logging.** Write one row per run with `run_id, trigger_key, started, finished, status, step_failed, error, retries`. Redact personal data. Keep logs per the retention policy.
10. **Test.** Use a sandbox sheet/inbox/CRM. Run: happy path, duplicate trigger, missing field, API 429/500 (mock or wrong URL), very long text, unicode names, and timezone edge (midnight, DST).
11. **Deploy.** Turn on in production, watch the first 20 runs, and add a heartbeat alert ("no successful run in N hours" for scheduled flows).
12. **Hand over** the runbook (`references/runbook-template.md`).

## Quality bar

- [ ] The trigger is documented, and its signature is verified when the source supports it
- [ ] Every side-effecting step is protected by a dedupe/idempotency key, and the duplicate-trigger test produces one outcome
- [ ] Only transient errors are retried, with backoff, and `Retry-After` is respected (RFC 9110 / RFC 6585 for 429)
- [ ] An error path exists and was tested: a human gets an alert with flow, step, record key and execution link
- [ ] A heartbeat or "no runs" alert is set for scheduled flows
- [ ] Secrets are only in the credential store or env vars. None in exports, screenshots or logs (OWASP ASVS 5.0 secrets management)
- [ ] Personal data is minimised and logs are redacted. A retention period is set (privacy law review by a professional)
- [ ] Timezone is explicit in every date step (store UTC, display local)
- [ ] The flow export or code is version-controlled, with a changelog
- [ ] The runbook is complete: owner, how to pause, replay, rotate credentials and restore

## Common mistakes

- **"New row" polling on a sheet people edit.** Sorting or inserting rows re-triggers old rows and duplicates emails. Use a status column or a unique ID with a dedupe store, or a form-submit trigger.
- **Retrying a non-idempotent step.** A timeout after the invoice was actually created causes the retry to create a second invoice. Check by key before creating, or use the API's idempotency key.
- **Errors only visible in the tool's history page.** Nobody looks, and failures go unnoticed for weeks. Set an error workflow or handler with an alert to a person.
- **Make "Ignore/Skip" everywhere to make it go green.** Data silently disappears. Skip only for known-harmless cases, and log what was skipped.
- **API keys in a Code node or URL query string.** They leak in exports and screenshots. Use credentials.
- **Self-hosted n8n without a backed-up encryption key.** A server rebuild means every credential must be re-created.
- **Hitting rate limits at 9:00 when every scheduled flow starts.** Stagger schedules and batch writes.
- **Dates without timezones.** Reminders go out an hour off after DST. Store UTC and convert at the edge.

## Verify before done

1. Run the test matrix in step 10 and show the run log with statuses.
2. Fire the same trigger twice and show that exactly one side effect occurred.
3. Force a failure (wrong credential or 500 mock) and show the alert received, with an execution link.
4. Export the flow and grep it for secrets (`token`, `key`, `password`, `Bearer`); expect none in plain text.
5. Have someone other than the builder follow the runbook to pause and replay one failed run.

## Handover

- Flow export (n8n JSON / Make blueprint / Zap screenshot set) or script repo with README
- Diagram + trigger/steps table + system-of-record list
- Credential list (names, owner, scope, rotation date), with no values
- Run log location, alert recipients and heartbeat schedule
- Runbook: pause, replay, rotate, restore, contacts
- Known limits: vendor rate limits and plan quotas (link to vendor pages)

## Examples

1. "When someone fills our Google Form, add them to the CRM, email a welcome PDF and notify sales in Slack." The agent delivers a webhook/form trigger, dedupe on response ID, CRM upsert by email, email with retry, Slack alert, an error workflow and a runbook.
2. "Every month, generate invoices from a sheet and email them — it sent some twice last month." The agent finds the polling or rerun cause, adds an invoice-number dedupe store and idempotent create, a dry-run mode, and a reconciliation summary email.
3. "Should we use Zapier, Make or n8n for 20k orders a day with custom logic?" The agent produces a decision memo with volume, logic, hosting and data-residency trade-offs, a recommendation and a migration plan.
4. "Our Make scenario stops randomly and nobody notices." The agent adds Retry handlers for transient errors, incomplete executions, alert routes, a heartbeat, and a log sheet.

## References

- `references/tool-choice.md`: Zapier vs Make vs n8n vs script decision guide and per-tool error features.
- `references/reliability-patterns.md`: idempotency keys, dedupe stores, backoff, rate limits and replay.
- `references/runbook-template.md`: copy-ready runbook.
- `references/sources.md`: official docs used.
