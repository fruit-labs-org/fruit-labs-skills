# BPMN 2.0 basics (OMG BPMN 2.0.2, ISO/IEC 19510)

## Element categories
| Category | Elements | Shape |
|---|---|---|
| Flow objects | Events, Activities, Gateways | circle, rounded rectangle, diamond |
| Connecting objects | Sequence flow, Message flow, Association | solid arrow, dashed arrow with open circle at start, dotted line |
| Swimlanes | Pool (a participant/organisation), Lane (role/system inside a pool) | rectangles |
| Artifacts / data | Data object, Data store, Group, Text annotation | page, cylinder, dashed box, bracket |

## Events
- Start (thin circle), Intermediate (double circle), End (thick circle).
- Common triggers: none, message (envelope), timer (clock), error, signal, conditional, escalation, terminate (end only).
- Use a timer intermediate event for "wait 2 days", a message start event for "order received", an error end event for failed outcomes.

## Activities
- Task (atomic): user task, service task (system), manual task, send/receive, business rule task, script task.
- Sub-process (collapsed with + marker) to hide detail; expand in a separate diagram.
- Markers: loop, multi-instance (parallel or sequential), compensation.

## Gateways
| Gateway | Marker | Split meaning | Join meaning |
|---|---|---|---|
| Exclusive (XOR) | X or blank | exactly one path by condition | pass on first arrival |
| Parallel (AND) | + | all paths | wait for all |
| Inclusive (OR) | O | one or more paths by condition | wait for all activated paths |
| Event-based | pentagon in circle | first event that happens wins (e.g. reply vs timeout) | - |
Always label outgoing conditions on exclusive/inclusive splits; consider a default flow.

## Rules that juniors break
- Sequence flow never crosses a pool boundary; communication between pools uses message flow.
- Message flow never connects elements inside the same pool.
- A gateway decides; it does not do work. Put the "check" task before the gateway, the question on the gateway.
- Match splits with joins of the same type (parallel split -> parallel join), or you create deadlocks or duplicate tokens.
- One start event per process level is easiest to read; several are allowed but explain them.
- Lanes are roles/systems, never named people.

## Approximating BPMN in Mermaid (no native BPMN type)
| BPMN | Mermaid flowchart |
|---|---|
| Start/End event | `S((Start))`, `E((Done))`; error end `X((Rejected))` + `classDef` red |
| Task | `T1[Approve request]` |
| Sub-process | `SP[[Check credit]]` (subroutine shape) |
| Exclusive gateway | `G1{Approved?}` with labelled edges `-->|Yes|` |
| Parallel gateway | `P1{{+}}` hexagon labelled "+" for split and join (state it in the legend) |
| Pool / lane | top-level `subgraph LANE [Role]` (lanes); a separate subgraph for an external pool |
| Message flow | dotted `-.->|message|` |
| Data store | `DB[(Orders DB)]` |
| Timer | node label `Wait 2 days` with a clock note, or a stadium shape `W([Wait 2 days])` |
State in a legend that the diagram is "BPMN-style" not BPMN-conformant. For conformant BPMN XML use a BPMN modelling tool.
