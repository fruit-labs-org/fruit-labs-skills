# Runbook: <AlertName>

- **Severity / routes to:** page → on-call (backup after 15 min)
- **What it means:** one sentence on the user impact (for example "Checkout requests are failing at more than 14× the budget rate")
- **Dashboards:** <links>. **Logs query:** `<query>`. **Traces:** <link>

## First checks (in order, under 5 min)
1. Was there a deploy or config change in the last 2 h? → If so, roll back: `<command>`
2. Upstream or provider status: <links>
3. Saturation: DB connections, disk, queue depth: `<commands>`

## Mitigations
| Situation | Action | Command / link | Risk |
|---|---|---|---|
| Bad deploy | rollback | `<cmd>` | low |
| Traffic spike | scale / rate-limit | `<cmd>` | medium |
| Dependency down | feature flag off / degrade | `<flag>` | low |

## Escalate
To whom, when (for example after 30 min without mitigation), and how.

## History
- YYYY-MM-DD: fired, cause, what helped (keep the last 5)
