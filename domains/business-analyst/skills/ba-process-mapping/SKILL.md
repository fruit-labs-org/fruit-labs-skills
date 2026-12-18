---
name: ba-process-mapping
description: Maps as-is and to-be business processes - BPMN 2.0 basics (events, activities, gateways, pools and lanes, sequence and message flows), choosing BPMN vs swimlane vs simple flowchart, Mermaid flowcharts with subgraph lanes and sequence diagrams in syntax-checked form, pain-point annotation, cycle time and handoff metrics, and to-be redesign traced to each pain. Use when the user asks for a "process map", "as-is / to-be", "swimlane diagram", "BPMN", "flowchart of our process", "Mermaid diagram", "where are the bottlenecks", or "redesign this workflow".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-analyst
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# As-is / to-be process mapping

You get an as-is map that the people doing the work agree is true, pain points tagged and measured, and a to-be map where every change traces to a pain point and a metric target. Diagrams are delivered as Mermaid source (`.mmd`) that has been syntax-checked or rendered, and follow BPMN 2.0 semantics (OMG BPMN 2.0.2, also ISO/IEC 19510) when the audience needs BPMN rigour. Analysis follows the BABOK v3 Strategy Analysis approach: current state, future state, then the change between them.

## Intake
1. **Which process, from which trigger to which end state?** Default: one process, one trigger, one outcome; split if there are several.
2. **Who will read the map?** Default: business stakeholders -> swimlane flowchart; process engineers or an automation/BPM tool -> BPMN 2.0; developers integrating systems -> sequence diagram as well.
3. **What data do we have?** (volumes, timestamps, ticket logs). Default: estimate from interviews and mark as estimates; ask for 1 month of timestamps if available.
4. **Level of detail?** Default: level 2 (activities a person or system does; 8-20 boxes). Level 1 = 5-7 value-chain steps; level 3 = procedure detail per task.
5. **Tool and format?** Default: Mermaid `.mmd` in the repo/docs (renders in many Markdown tools) + PNG/SVG export if the user allows a renderer. Use a BPMN tool (BPMN XML) when the model will be executed or exchanged.
6. **Improvement goal?** Default: reduce cycle time and handoffs without adding headcount.

## Output levels
- `quick`: one as-is flowchart with lanes and top 3 pain points.
- `standard` (default): as-is swimlane map, pain-point register, metrics baseline, to-be map, change list traced to pains.
- `detailed`: standard + sequence diagram for system interactions, exception paths, RACI per step, SIPOC.
- `expert`: detailed + BPMN-conformant model notes (event types, gateway semantics), value-added analysis per step, simulation-ready timings, transition plan.
- Audience: `beginner` adds a legend; `pro` drops it; `client-ready` uses business wording and hides IDs except PP/CH tags.

## Workflow
1. **Scope with SIPOC.** Suppliers, Inputs, Process (5-7 steps), Outputs, Customers. Fix trigger (start event) and end state(s), including failure ends ("request rejected").
2. **Pick the notation** (decision guide):
   - Simple flowchart: one actor or a quick explanation; no lanes.
   - Swimlane flowchart: 2+ roles/systems, focus on handoffs and waiting. Most business mapping ends here.
   - BPMN 2.0: model will be automated, simulated, audited, or exchanged between tools; need precise event/gateway semantics (message vs timer events, parallel vs exclusive split).
   - Sequence diagram: who calls whom and in what order between systems/actors; integration and API discussions.
   Mermaid has no BPMN diagram type (v13 lists 34 types; BPMN is not one). Use Mermaid for flowchart/swimlane/sequence and a BPMN tool for real BPMN. Mermaid v13 adds a native `swimlane` diagram (11.16-12.x: `swimlane-beta`); renderers often lag, so the default is `flowchart` with `subgraph` lanes.
3. **Map the as-is with the people who do the work.** Walk the last real case, not the procedure. Capture per step: actor, action (verb + object), system/tool, input/output, average and worst time, wait before it, error/rework rate. Include workarounds and exception loops; they are where the cost is.
4. **Draw it** with `references/mermaid-patterns.md`: copy `examples/as-is-order-approval.mmd`. Rules: one lane per role/system (top-level `subgraph ID [Label]`), verbs in boxes, decisions as `{Question?}` with labelled exits, start/end as `((Start))`/`((Done))`, node IDs short and ASCII, labels in brackets. Never use a bare lowercase `end` as a node ID.
5. **Tag pain points** on the diagram (`PP-n` in the label + `classDef pain`) and in the pain register: ID, step, symptom, evidence/number, root cause, impact (time, cost, risk, customer).
6. **Measure the baseline** (`references/analysis-metrics.md`): cycle time (trigger to end), touch time, wait time, process cycle efficiency = touch / cycle, handoffs (lane crossings), rework loops, volume. Count handoffs directly from the diagram: every arrow that crosses a lane.
7. **Design the to-be.** For each pain, apply the lightest effective fix: eliminate the step -> combine steps/roles -> reorder or parallelise -> automate -> standardise inputs. Each change gets `CH-n`, links to `PP-n`, and a target metric. Copy `examples/to-be-order-approval.mmd`; tag changes with `classDef change`.
8. **Add a sequence diagram** when systems talk to each other (`examples/approval-sequence.mmd`): `alt/else` for business decisions, `opt` for optional steps, `loop` for retries, `Note` for SLAs.
9. **Validate the syntax** (see Verify). Then **walk the to-be with the process owner and one doer** before it goes into a BRD (review gate).

## Quality bar
- [ ] One start trigger and explicit end state(s), including unhappy ends (BPMN start/end events).
- [ ] Every activity is verb + object and sits in exactly one lane (BPMN: activities belong to one lane).
- [ ] Every decision has a question label and all exits labelled (BPMN exclusive gateway semantics); parallel work shown as parallel, not as a decision.
- [ ] Communication between separate organisations/pools shown as messages (BPMN: message flow only between pools; sequence flow stays inside a pool). In Mermaid, use dotted `-.->` for message-like handoffs to external parties and say so in the legend.
- [ ] Exception and rework loops drawn, not only the happy path.
- [ ] Every pain point has evidence (number or quote) and a root cause.
- [ ] Every to-be change traces to a pain and a metric target; no "nice to have" redesign without a reason.
- [ ] Baseline metrics captured: cycle time, wait time, handoffs, rework rate, volume.
- [ ] Diagram source parses without error (proof shown) and labels fit (8-20 nodes per diagram; split bigger ones).
- [ ] As-is validated by at least one person who does the work.

## Common mistakes
- **Mapping the procedure, not reality.** The official version has no workarounds, so the to-be fixes nothing. Fix: walk the last real case; observe.
- **Jumping to the to-be.** Redesign before agreement on the as-is produces arguments about facts. Fix: sign the as-is first.
- **Too much on one diagram.** 60 boxes nobody reads. Fix: level 2 overview + sub-process diagrams.
- **Decisions without labels or with overlapping conditions** ("amount > 1000" and "amount >= 1000"). Fix: mutually exclusive, labelled exits.
- **Lanes by person name.** Breaks at the next reorg and leaks personal data. Fix: lanes are roles or systems.
- **Using a decision where work is parallel.** Implies only one path happens. Fix: show both branches and a join; in BPMN use a parallel gateway.
- **Mermaid gotchas:** lowercase `end` as a node ID breaks flowcharts; a node ID starting with `o` or `x` right after `---` makes circle/cross edges (`A---oB`); unquoted special characters in labels; a `%%` comment after code on the same line is a parse error; `direction` inside a subgraph is ignored when its nodes link outside it. Fix: short IDs, labels in `[ ]`, `<br/>` for line breaks, check syntax.
- **Automating a bad process.** Fix: eliminate and simplify before automating.

## Verify before done
Show the proof:
1. **Syntax check.** Pick the first option that is available; do not install anything without the user's permission.
   - If a mermaid package is already in some `node_modules`: `node scripts/mermaid_parse_check.mjs --mermaid /path/to/node_modules/mermaid diagrams/*.mmd` -> every line `OK`. (Parse only; tested with mermaid 12.4.1.)
   - If the user allows a download: `npx -y @mermaid-js/mermaid-cli -i diagram.mmd -o diagram.svg` renders it (pulls the CLI and a headless browser; large first download).
   - Otherwise: paste each file into https://mermaid.live and confirm it renders; screenshot or export SVG.
2. **Render and look.** Lanes in the intended order, no crossing spaghetti, labels readable. If the layout is poor, reorder lane declarations or switch `LR`/`TB`.
3. **Metrics recomputed** from the final diagram: handoff count, steps, loops - match the metrics table.
4. **Trace check**: every `PP-n` has a `CH-n` or an explicit "not addressed because"; every `CH-n` points to a `PP-n`.
5. Re-read the intake: audience and notation match.

## Handover
- `diagrams/as-is-<process>.mmd`, `diagrams/to-be-<process>.mmd`, optional `sequence-<process>.mmd`, plus SVG/PNG if rendered
- `process-analysis.md`: SIPOC, pain register, baseline vs target metrics, change list (CH -> PP -> metric)
- Client summary as plain bullets: top pains with numbers, proposed changes, expected impact, decisions needed

## Examples
1. "Map our current invoice approval process. Finance, budget owners and the ERP are involved; approvals often stall." -> As-is swimlane `.mmd`, pain register, handoff and cycle-time baseline.
2. "Design the to-be for this process and show what changes." -> To-be `.mmd` with CH tags, change list traced to pains, metric targets.
3. "Draw a sequence diagram of how the web shop, payment provider and warehouse system interact on checkout." -> Sequence `.mmd` with alt/opt blocks and SLA notes, syntax-checked.
4. "Should we use BPMN or just a flowchart for our onboarding process?" -> Decision with reasons and a starter diagram in the chosen notation.

## References
- `references/bpmn-basics.md` - BPMN 2.0 core elements and rules, and how to approximate them in Mermaid. Read when the audience expects BPMN.
- `references/mermaid-patterns.md` - tested Mermaid snippets and gotchas. Read before writing any `.mmd`.
- `references/analysis-metrics.md` - SIPOC, pain register, metrics, redesign heuristics.
- `examples/*.mmd` - as-is, to-be, sequence and v13 swimlane examples (parse-checked).
- `scripts/mermaid_parse_check.mjs` - offline syntax check using an existing mermaid install.
- `references/sources.md` - URLs.
