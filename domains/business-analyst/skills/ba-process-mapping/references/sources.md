# Sources

Checked 2026-12-18.

- Mermaid introduction (v13.0.0; 34 diagram types; no BPMN type; Mermaid Live Editor): https://mermaid.js.org/intro/
- Mermaid flowchart syntax (directions, shapes, edges, subgraphs, direction in subgraphs, classDef, `end` and `o`/`x` gotchas, `@{ shape }` since v11.3.0): https://mermaid.js.org/syntax/flowchart.html
- Mermaid sequence diagram syntax (actors, arrows, activation, notes, loop/alt/opt/par/critical/break, autonumber, box; `end` warning; hex colours not supported in box): https://mermaid.js.org/syntax/sequenceDiagram.html
- Mermaid swimlanes (v11.16.0+; `swimlane` keyword from v13, `swimlane-beta` earlier): https://mermaid.js.org/syntax/swimlanes.html
- Mermaid Live Editor: https://mermaid.live
- Mermaid CLI (mmdc usage `-i`/`-o`/`-t`/`-b`): https://github.com/mermaid-js/mermaid-cli
- BPMN overview (OMG standard, also ISO 19510; latest 2.0.2, January 2014; element categories): https://en.wikipedia.org/wiki/Business_Process_Model_and_Notation
- OMG BPMN 2.0.2 specification page: https://www.omg.org/spec/BPMN/2.0.2/ (refused automated access this session)

## Tested locally
- `examples/*.mmd` parsed OK with mermaid 12.4.1 via `scripts/mermaid_parse_check.mjs` (an existing install; nothing was installed). `swimlane-v13.mmd` parses on 12.4.1 only with the `swimlane-beta` keyword; the `swimlane` keyword (v13) was not tested locally.
- A deliberately broken flowchart was rejected with a parse error, so the check is meaningful. Parse-checking is not rendering; layout was not inspected.

## Not verified online this session
- Detailed BPMN rules (message flow only between pools, gateway join semantics, event types) are from the BPMN 2.0.2 specification as commonly taught; the OMG page could not be fetched.
- Process cycle efficiency thresholds are practitioner rules of thumb (Lean), not a standard.
