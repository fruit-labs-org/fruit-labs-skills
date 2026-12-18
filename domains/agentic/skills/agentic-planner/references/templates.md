# Planning templates

## docs/SPEC.md
```markdown
# <deliverable> spec
_Status: draft | approved YYYY-MM-DD_

## Goal
One sentence: who gets what, and why.

## Deliverables
- <file/format/size>, e.g. 60 s 3840x2160 30 fps ProRes master + 1080p social cut

## Constraints
- Deadline, stack, brand, hardware, budget class (no prices in the repo)

## Non-goals
- What we will not do in this round

## Acceptance (yes/no)
- [ ] Total length 1800 frames at 30 fps
- [ ] All on-screen claims match the source page
- [ ] Tests pass: `<command>`

## Gates
- G1 storyboard/contact sheet → G2 real proofs → G3 proofs with text → G4 expensive run

## Open questions (with defaults)
- Music: upbeat electronic, 120 BPM (default) — confirm?
```

## docs/TASKS.md
```markdown
| ID | Task | Owner | Depends | Files | Size | Acceptance |
|---|---|---|---|---|---|---|
| C1 | Contract files | lead | - | AGENTS.md, docs/SPEC.md, lib/shared.py | M | check_tasks OK; SPEC approved |
| U1 | Unit 1 | agent-1 | C1 | units/u1.* | L | proof in review/; matches range in UNITS table |
| G1 | Review gate | human | U1 | - | S | user says go |
```
Columns `ID` and `Depends` are required by `check_tasks.py`. `Owner`, `Files`, `Size` and `Acceptance` are checked when present. Separate dependencies and files with commas or spaces. Use `-` for none.

## Unit table (SHOTS / SCREENS / ENDPOINTS)
```markdown
| ID  | Range (global) | Length | Content | On-screen text | Owner task | Handles |
|-----|----------------|--------|---------|----------------|------------|---------|
| S01 | 1–150          | 150    | Hero reveal, push-in | "<headline>" | S1 | 12 frames each side |
| S02 | 151–270        | 120    | Detail macro | — | S1 | 12 |
```
- Ranges are global and inclusive. The sum of lengths equals the total in SPEC.
- Handles are extra frames rendered on each side so the edit can retime without re-rendering.
- For software, replace Range with route, endpoint or module path, and Length with an estimate.

## AGENTS.md contract section
```markdown
## Contract (all agents)
- Units: metres; 1 unit = 1 m. Up axis Z. Product origin at base centre, on the floor (Z=0).
- Real size of hero product: W x H x D = 0.142 x 0.058 x 0.142 m.
- Names: `<unit>_<part>` lowercase; files `units/<ID>.<ext>`; proofs `review/<ID>_vNN.png`.
- Import shared looks from `lib/look.py`; never define new materials/colours locally.
- Save a numbered copy after every change: `<ID>_NN.<ext>`; never overwrite the only good version.
- Run tools headless; never drive the user's open GUI app.
- Self-check before reporting: <command>; attach the proof path.
```

## docs/INTERFACES.md (software)
```markdown
## Types (source of truth: shared/types.ts)
- Order { id: string; totalCents: integer; currency: "USD" | "EUR"; items: OrderItem[] }

## Endpoints
- EP-07 POST /orders → 201 Order | 422 { errors: FieldError[] }

## Events
- order.created { orderId, totalCents } (emitted after commit)

## File handoffs
- units/<ID>/out/*.png 16-bit, sRGB, 1920x1080
```

## Assembly helper stub
```python
"""tools/assemble.py: combine units in table order. Agents: make your output fit this."""
UNITS = "docs/SHOTS.md"   # parse ID + global range
# for each unit: check out/<ID>/ has exactly <Length> frames, named by global frame number
# then concatenate / link into the master timeline; fail loudly on gaps or overlaps
```
