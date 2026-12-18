# Briefs, reviews and the phase board

## Build-agent brief (copy, fill, paste)
```
GOAL
Build <unit ID> (<one-line description>) as specified in docs/<UNITS>.md row <ID>.

READ FIRST (contract, do not change)
- AGENTS.md (sizes, names, axes, conventions)
- docs/SPEC.md, docs/<UNITS>.md, docs/INTERFACES.md
- lib/<shared module> (import from it; never redefine)

WRITE ONLY
- <exact paths>, plus numbered copies <ID>_NN.<ext> after every change
- Proofs: review/<ID>_v01.png (or test output)

RULED OUT
- Do not edit the contract, the shared module or other units' files. Propose changes in your report.
- Do not drive any open GUI app. Headless only.
- No installs, no network calls beyond <allowed>, no deploys.
- Neighbouring units <IDs> are owned by other agents.

DELIVERABLE
- <file, format, size/range>, e.g. frames 181–270 at 1920x1080 with 12-frame handles

SELF-CHECK (run and paste the output)
- <command>, e.g. `python3 tools/check_unit.py <ID>` or `pnpm test src/<area>`
- Look at your proof image. Does it match the spec row (text, framing, colours)?

REPORT (under 15 lines)
- status: done | partial | blocked
- files written
- self-check output (last lines)
- deviations from the contract and why
- questions for the lead
```

## Reviewer brief (one per batch, read-only)
```
Review units <IDs> against AGENTS.md and docs/<UNITS>.md. Do not edit files.
Check each unit for:
- ID and global range match, with no gaps or overlaps
- names, sizes and axes as in the contract
- imports come from the shared module (no local redefinitions)
- the proof exists and matches the spec text
Cross-unit: same look, scale and naming across all units; duplicated helpers or materials.
Report: a table of unit / pass-fail / issue / suggested fix, then the 3 most important fixes.
```

## Phase board (keep it in MEMORY.md under "In progress")
```
Phase 2 (started 14:05, 4 agents)
- [x] S1 shots 1–2 · agent-1 · review/S01_v02.png · check OK
- [ ] S2 shots 3–4 · agent-2 · running
- [ ] S3 shots 5–6 · agent-3 · FAILED: missing handle frames → resumed with sharper brief 14:31
- [x] S4 shots 7–8 · agent-4 · review/S07_v01.png · check OK
Reviewer: pending S2, S3
```

## Delegation sizing (from Anthropic's multi-agent research system)
- Simple fact-finding: 1 agent, about 3–10 tool calls.
- Comparisons: 2–4 subagents, about 10–15 calls each.
- Complex work: 10+ subagents with clearly divided responsibilities.
- Early versions spawned 50 subagents for simple queries. Embed the scaling rule in the lead's instructions.
- Multi-agent runs used about 15× the tokens of a chat. Use them when the task is valuable and parallelisable.

## Merge and dedupe checklist
- Assets: search for `.001`/`.002` suffixes, identical materials under different names, and unused data blocks.
- Code: duplicate components or utilities, two versions of one dependency, copy-pasted types that should come from `shared/`.
- Run the full check after the dedupe, not before.
- Merge worktree branches in plan order, and run tests after each merge.
