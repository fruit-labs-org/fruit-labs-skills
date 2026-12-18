# Runbook: <flow name>

| Field | Value |
|---|---|
| Purpose | When <trigger>, do <steps>, so that <outcome> |
| Tool / location | <n8n workflow ID / Make scenario / Zap name / repo path> |
| Owner (role) | <role, not personal contact details in public docs> |
| Alert channel | <channel or shared inbox> |
| Schedule / trigger | <webhook URL path / cron with timezone> |
| Normal volume | <runs per day, peak> |
| Systems touched | <source> → <targets> |
| Credentials | <credential names + scopes + rotation date> (no values) |
| Dedupe store | <table/data store + key format> |
| Run log | <location> |

## How to pause
- <exact click path or command> (e.g. toggle workflow inactive; disable Zap; scenario OFF)

## When an alert arrives
1. Open the execution link in the alert.
2. Classify: credential (401/403), data (400/422), vendor outage (5xx/timeout), rate limit (429), logic bug.
3. Fix per class (rotate or reconnect credential, correct the record, wait out the outage, slow the schedule, patch the flow).
4. Replay from the failed step with the same key, and note it in the run log.

## How to rotate a credential
- <steps>, test with one run, then revoke the old credential.

## Backup and restore
- Export location and frequency. For self-hosted: DB backup + `N8N_ENCRYPTION_KEY` stored separately.
- Restore test date: <date>

## Change log
- YYYY-MM-DD: <change> (<who, role>)
