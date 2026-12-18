# Capability gap register

## Maturity scale (0-5)
| Level | Meaning | Typical evidence |
|---|---|---|
| 0 | Not done | No process, no tool |
| 1 | Ad hoc / manual | Depends on individuals, spreadsheets, email |
| 2 | Repeatable | Same steps most times, not documented |
| 3 | Defined | Documented standard, tool supported |
| 4 | Measured | KPIs tracked, exceptions managed |
| 5 | Optimised | Continuous improvement from data |
Use the scale consistently; the absolute level matters less than the agreed difference.

## Register
| CAP | Capability (verb + noun) | Current (0-5) | Evidence | Target (0-5) | Gap | Dimension (process/people/tech/data/policy/partner) | Size S/M/L | Priority (MoSCoW) | Related REQ IDs | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| CAP-01 | Approve purchase orders | 1 | INT-02, email sample | 3 | 2 | process, tech | M | Must | BR-003, BR-004 | |

## Heat map (optional)
Group capabilities by area (rows) and colour by gap size; shows where change concentrates. In Markdown use the Gap column sorted descending; in a deck use colour.

## Dependencies between gaps
List gaps that must close before others ("data quality CAP-07 before reporting CAP-08"). These drive the transition roadmap and the schedule dimension of feasibility.

## Gap statement pattern
"<Capability> is at <current> because <evidence/cause>; the target is <target> because <driver>. Closing it needs <process/people/tech/data/policy change>."
