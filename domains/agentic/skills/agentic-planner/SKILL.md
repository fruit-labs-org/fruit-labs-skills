---
name: agentic-planner
description: Turn a brief into an agent-ready plan - a short SPEC, a TASKS table with IDs, owners, dependencies, files and acceptance criteria sized so each task fits one agent session, and the contract files every agent shares (AGENTS.md, MEMORY.md, a SHOTS/SPEC-style table with global IDs and ranges, a shared module, an assembly helper, interface definitions). Use when the user says "plan this", "break this down for agents", "make a task list", "split this into parallel work", "write the spec first", or before spawning several agents on one project.
license: MIT
metadata:
  author: Fruit Labs
  domain: agentic
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Agentic planner

You get a plan that several agents can execute in parallel without talking to each other, because everything they must agree on is written down first. The plan has a SPEC, a checked TASKS table that shows parallel waves, and contract files: exact names, sizes, IDs, ranges, interfaces, a shared module and an assembly helper. The standard: every task fits one agent session, every task has a yes/no acceptance test, and no two tasks in the same wave write the same file. Proven on real multi-agent productions. A 60-second 3D product film (all models, studio, 8 scenes and audio) was built in about 26 minutes by agents that shared one contract.

## Intake

1. **What is the deliverable, and what does "done" look like?** Default: derive it from the brief and write it as 3–6 checkable acceptance lines in SPEC.md, then confirm with the user.
2. **How many agents can run at once?** Default: 4–6 for building units, 1 lead. Fewer if one machine does heavy work (see `multi-machine-compute`).
3. **Which review gates does the user want?** Default: after the contract, after first proofs (stills, screenshots, a demo), and before any expensive or irreversible step (a long render, a deploy, paid generation).
4. **Fixed constraints?** Default: whatever the brief states (deadline, stack, sizes, brand). Ask only if a constraint changes the task split.
5. **What exists already?** Default: inspect the repo or folder. Plan around existing code, and never re-plan finished work recorded in MEMORY.md.

## Output levels

| Level | You produce |
|---|---|
| quick | A TASKS table (ID, task, depends, acceptance) and wave order, in chat |
| standard (default) | `docs/SPEC.md`, `docs/TASKS.md` (checked by `check_tasks.py`), `AGENTS.md` contract section, `MEMORY.md` |
| detailed | standard + the unit table (SHOTS/SCREENS/ENDPOINTS with global IDs and ranges), `docs/INTERFACES.md`, a shared module stub, an assembly helper stub, and briefs per task |
| expert | detailed + risk register, effort and duration estimate per wave, review-gate checklist, rollback point per wave |

Audience switch: **beginner** gets a one-paragraph plan summary on top. **pro** gets only the files. **client-ready** gets SPEC plus milestone/gate dates, without agent internals.

## Workflow

1. **Restate the brief as a SPEC** (`docs/SPEC.md`, under about 80 lines): goal, audience, deliverables, constraints, non-goals, acceptance criteria, gates. Note anything unclear as a question with a default. Get a "go" on the SPEC before writing tasks when the brief is ambiguous.
2. **Find the units.** Units are the pieces that can be built independently: models, scenes, screens, endpoints, chapters, test shards. Give each a **global ID** and its **global range or slot**. Examples:
   - shot `S03`, frames `181–270`
   - screen `SCR-04`, route `/checkout`
   - endpoint `EP-07` `POST /orders`

   Put them in one table (`docs/SHOTS.md`, `docs/SCREENS.md`, `docs/ENDPOINTS.md`). Ranges are global so that assembly is arithmetic, not negotiation.
3. **Write the contract before any agent starts:**
   - `AGENTS.md`: exact dimensions, units, axes and origins, naming, folder layout, file formats, coding conventions, and "never" rules (never drive the user's open GUI app, never overwrite the only good file).
   - **Shared module** (`lib/look.py`, `src/theme.ts`, `shared/types.ts`): materials, colours, tokens and types that every unit imports. Agents never redefine these.
   - **Interfaces** (`docs/INTERFACES.md`): function signatures, API schemas, event names, file handoff formats.
   - **Assembly helper** (`tools/assemble.py`, `scripts/compose.sh`): the one script that combines units. Write it as a stub now, so agents see how their output will be consumed.
   - `MEMORY.md`: the plan's current state.
4. **Cut tasks to session size.** One task means one agent, one unit (or two small units), owning its own files. Sizes:
   - S: under 30 minutes of agent time
   - M: 30–90 minutes
   - L: 90–180 minutes
   - Anything bigger is split.

   Each task names the files it writes, its dependencies, and an acceptance test that a reviewer can check yes/no (a command passes, a still exists and matches the spec, the frame count equals the range).
5. **Order into waves.** Wave 1 is contract and foundations, Wave 2 builds units in parallel, Wave 3 handles composites, then gates, then assembly. Run:
   ```bash
   python3 scripts/check_tasks.py docs/TASKS.md
   ```
   It checks unique IDs, unknown dependencies, cycles, missing owners and acceptance, sizes, and two tasks in one wave writing the same file. It then prints the waves. Fix every problem it reports.
6. **Put the gates in the task list.** Gates are tasks owned by the human (`G1`, `G2`) and depend on the proofs they judge. Typical gates: storyboard or contact sheet → real proofs → proofs with final text on → expensive run.
7. **Write one brief per task** (see `multi-agent-orchestration` for the template): goal, files to read, files to write, what's ruled out, the deliverable, and the self-check. Briefs point to the contract files instead of restating them.
8. **Record the plan** in `MEMORY.md`: current wave, next steps, and each decision with its reason. That way a new lead can resume.

## Quality bar

- [ ] SPEC has acceptance criteria that can be checked yes/no, plus non-goals
- [ ] Every unit has a global ID and a global range or slot, and the ranges don't overlap or leave gaps (sum = total)
- [ ] AGENTS.md states exact units, sizes, names, axes and origins, or the code conventions
- [ ] The shared module and interfaces exist before Wave 2 starts
- [ ] `check_tasks.py` exits 0
- [ ] No task is bigger than L. Every task has an owner, dependencies, the files it writes, and acceptance criteria.
- [ ] No two tasks in one wave write the same file
- [ ] Human gates appear as tasks before every expensive or irreversible step
- [ ] MEMORY.md shows the current wave and Next steps

## Common mistakes

| Mistake | Why it happens | Fix |
|---|---|---|
| Spawning agents before the contract exists | Eagerness. "They'll figure it out." | Agents invent different scales, names and origins, and the units don't fit. Write the contract first: it takes 10 minutes and saves hours. |
| Local ranges per unit ("frames 1–90" in every shot) | Each agent thinks locally | Use global ranges in one table. Assembly becomes concatenation. |
| Two tasks editing one file | The split followed features, not files | Split by file ownership. Shared files belong to the lead. |
| Tasks too big ("build the app") | The planner didn't estimate | Use the S/M/L sizes. If a task needs more than one session, split it at a checkpoint with a proof. |
| Acceptance that can't be checked ("looks good") | Vague briefs | Write a command, a count, a file that exists, a screenshot compared with the spec, or a human gate. |
| Each agent defining its own materials or tokens | No shared module | One shared module, imported everywhere. Duplicates surface at merge (`.001` materials, two `Button` components). |
| Gates left out of the plan | Gates are seen as "meetings" | Make gates tasks with dependencies, so nothing expensive can start before them. |
| Fonts and text judged only at the end | Text is seen as polish | Put text on early proofs. Users judge typography first. |

## Verify before done

1. `python3 scripts/check_tasks.py docs/TASKS.md` prints the waves and `OK`. Paste the output.
2. Sum of unit ranges = the total (frames, pages, routes) in SPEC. Show the arithmetic.
3. Every file that a task's acceptance mentions is listed in some task's Files column.
4. A fresh agent given one brief plus the contract files can say what it will produce and how it will check it, without asking. Spot-check 1 brief.
5. The user approved SPEC (and gate G1, if the plan reached it).

## Handover

- `docs/SPEC.md`, `docs/TASKS.md`, the unit table, `docs/INTERFACES.md`, `AGENTS.md`, `MEMORY.md`
- The shared module and assembly helper stubs
- One brief per Wave 2 task, ready to paste into agents
- A short note: waves, how many agents per wave, where the gates are, and the first command to run

## Examples

1. "Plan a 60-second product film that 6 agents can build in parallel." → SPEC, a SHOTS table with global frame ranges and on-screen text, AGENTS.md with real-world dimensions and origins, a shared look module, an assembly helper, and TASKS in 5 waves with 2 gates.
2. "Break this SaaS feature (billing + usage dashboard) into tasks for Codex and Claude." → ENDPOINTS and SCREENS tables, `INTERFACES.md` with request and response types, and tasks split by file ownership. The checker shows 3 waves with a maximum width of 4.
3. "Write the spec first, then a task list I can hand to agents tomorrow." → SPEC + TASKS + MEMORY.md with Next steps, so any agent can start Wave 1 cold.
4. "Our agents keep producing pieces that don't fit together." → An audit of the current split, a contract (naming, sizes, interfaces, shared module), and re-cut tasks.

## References

- `references/templates.md`: SPEC, TASKS, unit table, INTERFACES and contract section of AGENTS.md. Read when writing the files.
- `references/sizing.md`: how to size and split tasks, choose wave width and place gates.
- `examples/TASKS.sample.md`: a checked sample (9 tasks, 5 waves).
- `scripts/check_tasks.py`: read-only task-table checker.
- `references/sources.md`: sources.
