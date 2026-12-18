# Tasks: 60 s product film (sample)

Contract files: `AGENTS.md`, `docs/SPEC.md`, `docs/SHOTS.md`, `lib/look.py`, `tools/assemble.py`.
Sizes: S < 30 min, M 30–90 min, L 90–180 min of one agent session.

| ID | Task | Owner | Depends | Files | Size | Acceptance |
|---|---|---|---|---|---|---|
| C1 | Write contract: AGENTS.md, SPEC.md, SHOTS.md, look module, assembly helper | lead | - | AGENTS.md, docs/SPEC.md, docs/SHOTS.md, lib/look.py, tools/assemble.py | M | Every shot has a global frame range; look module imports cleanly; human approved SPEC |
| M1 | Hero product model | agent-1 | C1 | assets/product.blend | L | Real-world size per AGENTS.md; origin at base centre; proof still in review/ |
| M2 | Studio and lighting look | agent-2 | C1 | assets/studio.blend | M | Uses lib/look.py materials only; proof still in review/ |
| M3 | Render benchmark on both machines | agent-3 | C1 | docs/BENCH.md | S | Seconds per frame per machine at final settings, written to BENCH.md |
| M4 | Music bed and beat grid | agent-4 | C1 | audio/bed.wav, docs/BEATS.md | M | Length = film length ±0.1 s; cut points listed in frames |
| S1 | Shots 1–2 | agent-1 | M1, M2 | shots/s01.blend, shots/s02.blend | L | Frame ranges match SHOTS.md; proof stills; numbered save copies |
| S2 | Shots 3–4 | agent-2 | M1, M2 | shots/s03.blend, shots/s04.blend | L | Same as S1 |
| G1 | Review gate: storyboard contact sheet with titles | lead | S1, S2, M4 | review/sheet_v01.png | S | Human says go in writing |
| A1 | Assemble, dedupe materials, render | lead | G1 | out/ | L | No duplicate `.001` materials; frame count = SHOTS total |
