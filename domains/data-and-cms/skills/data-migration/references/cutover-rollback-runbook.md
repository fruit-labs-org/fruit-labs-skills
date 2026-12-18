# Cutover and rollback runbook (templates)

## Strategy choice
| Situation | Use | Why |
|---|---|---|
| Small/medium dataset, business can pause edits for hours | Big-bang with content freeze | Simplest; one reconciliation |
| Can't freeze (orders 24/7) | Bulk load early + delta sync by `updated_at` until switch | Freeze shrinks to minutes |
| Many teams/entities, high risk | Phased by entity or section, old system read-only per phase | Smaller blast radius, longer double-running |
| Old and new must both run for weeks | Avoid if possible; if forced, one system is master per entity, sync one way | Two-way sync creates conflicts nobody owns |

## Cutover runbook
| # | Step | Owner | Planned time | Done at | Evidence |
|---|---|---|---|---|---|
| 0 | Go/no-go for starting: rehearsal passed, backups restore-tested, people available | lead | T-24h | | |
| 1 | Announce freeze; disable edits/checkout or put old site in maintenance | ops | T0 | | |
| 2 | Final export; record row counts + `csv_profile.py` fingerprint | data | T0+10m | | |
| 3 | Backup target (snapshot / `pg_dump -Fc`) | ops | | | |
| 4 | Run transform + load (same scripts as rehearsal, no edits) | data | | | |
| 5 | Reconcile (`reconcile_csv.py`, orphan SQL) | data | | | |
| 6 | Smoke test: top 20 pages/flows, search, checkout/forms | QA | | | |
| 7 | **Go/no-go gate** against the criteria below | owner | deadline fixed in advance | | |
| 8 | Switch: DNS / redirects live / app config | ops | | | |
| 9 | Verify redirects sample + monitoring green | QA | | | |
| 10 | Unfreeze; announce | lead | | | |

## Go/no-go criteria (decide before the day)
- Reconciliation clean or only signed exceptions.
- Smoke tests pass on all critical flows.
- Elapsed time leaves enough window to roll back fully.
- If any criterion fails at the deadline → roll back, don't "fix forward" under pressure unless the fix is trivial and tested.

## Rollback plan
- **Trigger:** named criteria (e.g. checkout fails, data mismatch on money columns, >N% of top URLs 404) and the person allowed to call it.
- **Point of no return:** the moment new writes land only in the new system. Before it: switch back = revert DNS/redirects + unfreeze old. After it: you also need to replay new records back to the old system, so plan a reverse export.
- **Steps:** revert routing/DNS (note TTL: lower it to a short value days before so the switch-back propagates quickly) → restore old system to writable → export anything written to new system since switch → communicate.
- **Rehearse it once** on staging and record the time.

## After go-live
- Keep old system read-only (not deleted) until sign-off + agreed retention.
- Daily for 2 weeks: 404 log, redirect hit counts, search coverage, error rates, support tickets mentioning missing data.
- Keep redirects ≥ 1 year (Google site-move guidance); longer if backlinks keep arriving.
