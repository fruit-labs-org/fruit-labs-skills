# Process analysis: SIPOC, pain register, metrics, redesign

## SIPOC
| Suppliers | Inputs | Process (5-7 steps) | Outputs | Customers |
|---|---|---|---|---|

## Step capture sheet (as-is)
| Step | Lane (role/system) | Action (verb + object) | Tool | Input | Output | Touch time (avg/worst) | Wait before | Rework % | Volume |
|---|---|---|---|---|---|---|---|---|---|

## Pain register
| PP | Step | Symptom | Evidence (number/quote) | Root cause | Impact (time/cost/risk/customer) | Addressed by CH |
|---|---|---|---|---|---|---|

Root cause: ask "why" until you reach a policy, a missing input, a capacity limit, a tool gap or a skill gap.

## Metrics
- **Cycle time** (lead time): trigger to end state, per case. Report median and 90th percentile, not only average; averages hide the long tail customers complain about.
- **Touch time**: time someone actively works on the case.
- **Wait time** = cycle - touch.
- **Process cycle efficiency** = touch / cycle. Office processes are often far below 25%; most of the gain is in waiting, not in working faster.
- **Handoffs**: number of lane crossings on the main path. Each handoff adds a queue and a chance of loss.
- **Rework rate / first-pass yield**: % of cases sent back at least once.
- **Volume and peaks**: cases per day/week, peak days.
- **Cost driver count** (no money values): number of touches x roles involved.
Data sources: system timestamps (best), ticket logs, email dates, sampling 20-30 cases by hand, interview estimates (mark as estimates).

## Redesign heuristics (apply in this order)
1. Eliminate: steps that add no value for the customer or a legal need (re-keying, duplicate approvals, status-chasing emails).
2. Combine: let one role do adjacent steps (removes a handoff).
3. Reorder / parallelise: do independent checks at the same time.
4. Right-size controls: approval thresholds by risk; auto-approve below the limit.
5. Standardise inputs: validated forms at the start remove downstream rework.
6. Automate: only after 1-5; automate the rule, not the workaround.
7. Measure: put the timestamp capture in the to-be so the next baseline is free.

## Change list
| CH | Change | Fixes PP | Metric | Baseline | Target | Owner (role) | Dependency |
|---|---|---|---|---|---|---|---|
