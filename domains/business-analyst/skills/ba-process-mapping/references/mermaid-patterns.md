# Mermaid patterns (syntax-checked)

The files in `examples/` parse with mermaid 12.4.1 (`scripts/mermaid_parse_check.mjs`); the `swimlane` keyword in `swimlane-v13.mmd` needs Mermaid 13 (it parsed as `swimlane-beta` on 12.4.1). Current Mermaid is v13; your renderer (wiki, docs site, Git host) may run an older version, so stick to the conservative subset below.

## Conservative subset
```
%% LR or TB. Top-level subgraph = lane.
%% direction inside a subgraph is ignored if its nodes link outside it.
flowchart LR
    subgraph L1 [Role A]
        direction TB
        S((Start)) --> A[Do thing]
    end
    subgraph L2 [System B]
        B{Valid?}
        C[(Orders DB)]
    end
    A --> B
    B -->|Yes| C
    B -->|No| A
    A -.->|email| X[External party]
    classDef pain fill:#ffe5e5,stroke:#c00,stroke-width:2px
    class A pain
```
Shapes: `[rect]` `(rounded)` `([stadium])` `[[subroutine]]` `[(cylinder)]` `((circle))` `{decision}` `{{hexagon}}`.
Edges: `-->` arrow, `-->|label|` or `-- label -->`, `-.->` dotted, `==>` thick, `---` line.
Comments: lines starting `%%`. Line breaks in labels: `<br/>`.

## Gotchas
- `%%` comments must be on their own line. A trailing comment after code (`flowchart LR %% note`) is a parse error (confirmed on 12.4.1).
- Lowercase `end` as a node ID or bare label breaks flowcharts; use `End`/`Done`.
- `A---oB` / `A---xB` become circle/cross edges; add spaces or rename IDs.
- Special characters `( ) [ ] { } " ;` inside labels: wrap the label in quotes, e.g. `A["Check (manual)"]`.
- Node IDs: short ASCII, no spaces; the label carries the words.
- A node belongs to the subgraph where it is first defined; define nodes inside their lane before linking from elsewhere.
- Keep diagrams to about 8-20 nodes; split into sub-process diagrams beyond that.
- `classDef` colours are fine; in sequence `box` declarations hex colours are not supported (use named colours or rgb()).
- Newer shape syntax `A@{ shape: rect }` needs v11.3+; avoid for portability.

## Sequence diagram subset
```
sequenceDiagram
    autonumber
    actor U as Customer
    participant W as Web shop
    participant P as Payment provider
    U->>W: Place order
    W->>P: Authorise payment
    alt Authorised
        P-->>W: OK
        W-->>U: Confirmation
    else Declined
        P-->>W: Declined
        W-->>U: Ask for another card
    end
    Note over W,P: Timeout 30 s, then retry once
```
Arrows: `->>` call, `-->>` reply, `-)` async, `-x` failed. Blocks: `loop`, `alt/else`, `opt`, `par/and`, `critical/option`, `break`. In sequence diagrams wrap the word end in brackets if it must appear in a message: `(end)`.

## Native swimlane (Mermaid 13)
```
swimlane LR
    subgraph REQ [Requester]
        submit[Submit PO]
    end
    subgraph SYS [ERP system]
        check{Over limit?}
    end
    submit --> check
```
Use only if you confirmed the renderer runs Mermaid 13 (`swimlane-beta` on 11.16-12.x).

## Validation options (in order)
1. Existing install: `node scripts/mermaid_parse_check.mjs --mermaid /path/to/node_modules/mermaid file.mmd`
2. With the user's permission: `npx -y @mermaid-js/mermaid-cli -i file.mmd -o file.svg` (downloads the CLI and a headless browser).
3. Browser: https://mermaid.live (paste, check, export SVG/PNG). Don't paste confidential process details into a public site without the user's OK.
