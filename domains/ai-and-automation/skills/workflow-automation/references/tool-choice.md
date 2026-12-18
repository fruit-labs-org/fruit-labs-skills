# Choosing the tool

| Need | Zapier | Make | n8n | Script |
|---|---|---|---|---|
| Owner is non-technical, linear flow, popular SaaS apps | Best | Good | OK | Poor |
| Branching, iterators, array mapping | OK | Best | Best | Best |
| Self-hosting or data residency | No | No | Yes (self-host) | Yes |
| Custom code inside the flow | Limited code steps | Limited | JS/Python Code node | Full |
| High volume / long-running jobs | Plan-quota bound | Operation-quota bound | Scales with your infra (queue mode) | Scales with your infra |
| Tests, code review, CI | Weak | Weak | Medium (JSON in git) | Strong |
| Ops burden | Lowest | Low | Medium-high if self-hosted | Highest |

Decision rules:
- **Start with what the client already has** unless it fails a hard requirement (residency, volume, logic).
- **Choose n8n self-hosted only** when someone will patch, back up and monitor it. Otherwise use the managed cloud.
- **Choose a script** when the logic needs unit tests, the flow is core revenue, or no-code quotas make it fragile.
- **Avoid splitting one business process across two tools.** Debugging across them is painful.

Pricing models differ (tasks, operations, executions). Estimate runs × steps and compare on the vendor pricing pages. Don't quote numbers from memory.

## Error-handling features (verified 2026-12-18)

**n8n**
- **Error workflow:** set per workflow in Workflow Settings, and it must start with the **Error Trigger** node. One error workflow can serve many workflows.
- **Error data:** includes `execution.id` and `execution.url` (only when the execution was saved; absent when the trigger node itself failed), `execution.retryOf` (on retries), `workflow.name`, and the error message and stack.
- **Stop And Error node:** fails an execution on your own conditions, which fires the error workflow.
- **Node settings:**
  - *Retry On Fail*: reruns the node until it succeeds, with retry count and wait configurable in the node.
  - *On Error*: Stop Workflow / Continue / Continue (using error output).
  - *Always Output Data*: beware infinite loops on IF nodes.
  - *Execute Once*.
- **Self-host:** `N8N_ENCRYPTION_KEY` encrypts stored credentials. If it's lost, credentials must be re-created. n8n won't start on an existing DB with a different key, and in queue mode the same key is needed on all main, worker and webhook processes.

**Make**
- **Error handlers:**
  - **Skip:** ignore and continue with the next bundles.
  - **Retry:** store incomplete executions, with automatic or manual retry.
  - **Resume:** substitute a value and continue.
  - **Commit:** stop and keep changes.
  - **Rollback:** stop and revert where supported.
- Older docs and blog posts call some of these Ignore and Break. Check the current names in the UI.

**Zapier**
- **Autoreplay:** automatically replays Classic Zap runs with an errored status, but not safely halted runs. Available on Professional, Team and Enterprise (not Free). It's enabled account-wide by the owner or super admin, with a per-Zap override (use account setting / always / never).
- Some Human-in-the-Loop steps don't autoreplay.
- The retry count and schedule weren't stated on the page checked, so read the current help article before promising timings.
