# Lesson and postmortem templates

## MEMORY.md lesson (always, 3–6 lines)
```markdown
- YYYY-MM-DD: LESSON <short title>
  - Symptom: <what was seen, exact text or file>
  - Cause: <mechanism: X does Y when Z>
  - Fix: <what changed, where; commit/backup>
  - Spot it next time: <check, command or sign>
```
Put lasting rules (for example "always retime with keyframes") in `AGENTS.md` under Gotchas, and keep the dated entry in `MEMORY.md` under Log.

## Postmortem (expert level, blameless)
```markdown
# Postmortem: <title>   (status: draft/final, date)
## Summary         2–3 sentences: what broke, impact, duration
## Impact          users/jobs/data affected; numbers
## Timeline        UTC times: detected, acknowledged, mitigated, resolved
## Root cause      mechanism; why it was possible
## Contributing factors   missing test, alert, docs, process
## What went well / what was hard
## Action items    | action | type (prevent/detect/mitigate) | owner | due |
## Evidence        links to logs, frames, diffs, repro
```
Rules:
- Describe systems and decisions, not people.
- Every action item has an owner and a due date.
- "Be more careful" is not an action item.
