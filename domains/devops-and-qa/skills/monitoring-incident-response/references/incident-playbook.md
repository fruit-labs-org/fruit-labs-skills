# Incident playbook

## Severities (adapt the numbers to the business)
| Sev | Meaning | Response | Updates |
|---|---|---|---|
| SEV1 | Critical journey down or data loss/exposure for many users | Page now, all hands, IC assigned | every 30 min |
| SEV2 | Major degradation, or a critical journey down for a subset | Page on-call, IC assigned | every 60 min |
| SEV3 | Minor degradation, workaround exists | Business hours | at start and at resolution |
Escalate when in doubt. Downgrading later is cheap.

## Roles (Google IMAG model, scaled down)
- **Incident Commander (IC):** owns the incident. Sets the priorities, delegates, decides on rollback or failover, and holds every role not yet delegated. Doesn't type fixes.
- **Ops lead:** the only person (or team) changing production. Announces each change before making it.
- **Comms lead:** status page, client and internal updates, on the cadence above.
- **Scribe:** timeline in UTC: what was seen, what was done, and the results.
- Hand over explicitly: "You are now IC" / "I am IC."

## First 10 minutes checklist
- [ ] Declare: channel or document `inc-<date>-<slug>`, severity, IC named.
- [ ] Impact: which journeys, how many users, since when (check the SLI graph).
- [ ] What changed? Recent deploys, config, DNS, certificates, provider status pages, traffic spikes.
- [ ] Mitigation options ranked by speed and safety: rollback, feature flag off, failover, scale up, block traffic, maintenance page.
- [ ] First status update posted.

## Mitigation rules
- Mitigate before you find the root cause. Keep the evidence (logs, a snapshot of the bad state) where it's cheap to do so.
- Change one thing at a time, and log the time and result.
- Back up configs before edits. No destructive operations (data deletes, force pushes) without the IC's explicit decision.
- Security incidents (suspected breach): preserve evidence, rotate credentials, and involve the owner. Legal or notification duties may apply, so advise professional advice.

## Communication templates
**Investigating:**
> We're investigating <symptom> affecting <who/what> since <time UTC>. Next update by <time>.

**Identified or mitigating:**
> We've identified <plain-language cause, if known> and are <action>. <Workaround if any>. Next update by <time>.

**Resolved:**
> <Service> has been operating normally since <time UTC>. Impact: <summary>. We'll share a summary of what happened and what we're changing.

Rules: plain words, no blame, no guesses stated as facts, and timestamps in UTC plus the customers' local zone if relevant.

## After resolution
- Watch the SLI and the synthetic checks for 30+ minutes before closing.
- Postmortem within 5 working days (SEV1/2). Blameless. Action items typed as prevent, detect or mitigate, each with an owner and a due date.
- Update the runbooks and alerts that would have helped. Add the lesson to `MEMORY.md`.
