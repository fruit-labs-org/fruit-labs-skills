# Risk register template

## Columns
| Field | Content |
|---|---|
| id | R-001 (never reused) |
| statement | Because <cause>, <event> may occur, which would <effect on objective> |
| category | scope, schedule, cost, quality, technical, people, supplier, legal/compliance, data, change adoption |
| objective affected | which project objective or success measure |
| probability (1-5) | see scale |
| impact (1-5) | highest of the impact dimensions |
| score | probability x impact (1-25) |
| proximity | when it could occur (date or phase) |
| owner | one role |
| response | avoid / mitigate / transfer / accept (active/passive) / escalate; opportunities: exploit / enhance / share / accept |
| actions | concrete steps, owner, due date |
| trigger | early-warning sign that the risk is happening |
| residual score | after response |
| contingency | effort/time set aside if accepted actively (for estimate roll-up) |
| status | open / closed / occurred (-> issue) / escalated |
| last reviewed | date |

## Probability scale (example; agree per project)
| 1 Rare <10% | 2 Unlikely 10-30% | 3 Possible 30-50% | 4 Likely 50-70% | 5 Almost certain >70% |

## Impact scale (example)
| Level | Schedule | Effort/cost | Scope/quality | Reputation/compliance |
|---|---|---|---|---|
| 1 | < 1 week | < 2% of budget | cosmetic | none |
| 2 | 1-2 weeks | 2-5% | minor function degraded | internal complaint |
| 3 | 2-4 weeks | 5-10% | Should requirement lost | client complaint |
| 4 | 1-2 months | 10-20% | Must requirement at risk | formal escalation |
| 5 | > 2 months | > 20% | objective not met | regulatory breach, public |

## Heat map bands
- 15-25 red: escalate to sponsor, response mandatory, review weekly
- 8-14 amber: active response, review every cycle
- 1-7 green: accept/monitor, review monthly

## Response guide
| Response | When | Example |
|---|---|---|
| Avoid | Cause can be removed at acceptable cost | Use the proven library instead of a new one |
| Mitigate | Can reduce P or I | Spike in sprint 1; prototype with users; second supplier |
| Transfer | Another party is better placed | SLA penalties, fixed-price sub-contract, insurance |
| Accept (active) | Response costs more than exposure | Contingency of P x I days in the estimate |
| Accept (passive) | Low score | Monitor at review |
| Escalate | Outside project authority | Organisation-wide hiring freeze |

## Risk contingency (feeds ba-estimation)
Sum over actively accepted/mitigated risks of probability (as %) x impact (days). Example: 40% x 10 d + 20% x 15 d = 7 d. Show separately from estimate-uncertainty contingency.

## Review agenda (30 min)
1. New risks since last review (5 min)
2. Top 5 by score: trend, actions due, triggers hit (15 min)
3. Close/expire, convert occurred risks to issues (5 min)
4. Escalations and decisions needed (5 min)

## RAID companions
- Assumptions log: assumption, owner, confirm-by date, impact if false.
- Issues log: issue, impact, owner, action, due, status.
- Dependencies log: what we need, from whom, by when, status.

## Example rows
| id | statement | P | I | score | owner | response | trigger |
|---|---|---|---|---|---|---|---|
| R-001 | Because the legacy data has no unique customer key, duplicate customers may be migrated, which would break reporting accuracy at go-live | 4 | 4 | 16 | Data lead | Mitigate: de-duplication rules + 2 rehearsal loads | Rehearsal 1 duplicate rate > 1% |
| R-002 | Because approvers sit on two steering bodies, BRD sign-off may slip beyond 10 working days, which would delay build start by 2+ weeks | 3 | 3 | 9 | Sponsor | Mitigate: book sign-off session at kick-off; delegate authority | No approval 5 days before date |
