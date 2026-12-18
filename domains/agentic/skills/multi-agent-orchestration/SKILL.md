---
name: multi-agent-orchestration
description: Run several AI agents in parallel on one project and get parts that fit - shared spec and contract first, narrow scopes (one unit per agent, in phases), complete briefs (goal, files, what's ruled out, deliverable, self-check), isolation with git worktrees, human review gates, one reviewer per batch, load limits per machine, a merge and dedupe step, and failure handling with resume or retry. Covers Claude Code subagents, the Claude Agent SDK and Codex subagents. Use when the user says "use parallel agents", "spawn subagents", "split this across agents", "fan out", "run a swarm", or a job is too big for one session.
license: MIT
metadata:
  author: Fruit Labs
  domain: agentic
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Multi-agent orchestration

You get parallel work that is faster than one agent, and still correct. Every agent builds against the same written contract, in its own files or worktree, and proves its output before reporting. A lead merges and dedupes, and the human approves at gates. The standard: units assemble without hand-fixing, no agent's work is silently lost, and nothing expensive or irreversible runs without a "go". Proven on a 60-second 3D product film: all models, the studio, 8 scenes and audio, built in about 26 minutes by 6 then 4 parallel agents.

## Intake

1. **Is there a plan with a contract?** Default: if not, run `agentic-planner` first (SPEC, TASKS, AGENTS.md contract, shared module). Never fan out without one.
2. **Which runtime?** Default: whatever the user is in. That's Claude Code subagents, the Claude Agent SDK `agents` option, Codex subagents, or separate CLI sessions in separate worktrees.
3. **How many at once?** Default: 4–6 building agents, plus 1 reviewer per batch. Cap heavy jobs at one per machine.
4. **Where do gates sit?** Default: after the first proofs, after proofs with text or copy on, and before any expensive or irreversible run.
5. **Can agents write to the same repo?** Default: yes, but each in its own files. Use a worktree per agent when they edit code in overlapping areas.

## Output levels

| Level | You produce |
|---|---|
| quick | 2–3 subagents for independent read-only work (research, audits). The lead merges the findings. |
| standard (default) | One phase of 4–6 build agents against a contract, self-checked proofs, one reviewer, a merge with dedupe, and a gate |
| detailed | Two or more phases (units, then composites), a worktree per agent, a progress board in MEMORY.md, and a retry policy |
| expert | detailed + a scripted fan-out (SDK or workflow), caps on concurrency, depth and budget, a load-aware scheduler across machines, and post-run metrics |

Audience switch: **beginner** narrates each phase in a line. **pro** reports only the board and results. **client-ready** shows only gate proofs and decisions.

## Workflow

1. **Contract first.** Check that `AGENTS.md` (exact sizes, names, axes, conventions), the unit table with global IDs and ranges, the shared module, the interfaces and the assembly helper all exist. If any is missing, stop and write it (see `agentic-planner`).
2. **Pick isolation per agent:**
   - **Separate files** (one unit = one file, with handles): enough for assets, scenes and docs.
   - **Git worktree per agent:** for code. Use `git worktree add ../<project>-<task> -b ai/<task>`, or Claude Code subagents with `isolation: worktree`, or `claude --worktree <name>`. A branch can be checked out in only one worktree. Copy gitignored files like `.env` with `.worktreeinclude` (Claude Code) or by hand.
   - **Read-only agents** (tools limited to read, grep and glob): for research and review.
3. **Write each brief** (template in `references/briefs.md`). A brief contains:
   - the goal (one unit)
   - files to read (the contract) and files to write (only its own)
   - what is ruled out
   - the deliverable path and format
   - the self-check command and proof
   - the report format

   A fresh subagent sees none of your conversation, so the brief is all it knows. Pass paths, not pasted file contents.
4. **Launch the phase in parallel.** Send all of them in one message or one loop.
   - Phase 1: one unit per agent (about 6).
   - Phase 2: composites, two units per agent (about 4), each unit in its own file.
   - Agents run tools headless. They never drive the user's open GUI app.
5. **Watch the load, not just the agents.** Six agents each running a renderer, a bundler or a test suite will saturate one machine: a real run reached a load average above 100. Cap heavy jobs at one per machine. Send previews or tests to a second machine (`multi-machine-compute`). Light agents (writing, planning) don't count toward the cap.
6. **Self-check, then one reviewer per batch.** Each agent runs its acceptance check and returns proof paths. Then one reviewer agent (read-only, with the brief and contract) checks the whole batch against the contract: ranges, names, sizes, interfaces. One reviewer sees cross-unit inconsistencies that per-agent reviews miss. Agents can't listen, so a human checks audio by ear.
7. **Merge and dedupe.** The lead assembles with the assembly helper. Then:
   - Remove duplicates created by merging: `.001`-suffixed materials, twin components, repeated dependencies, copy-pasted helpers.
   - Re-run the full test or render check after the dedupe.
   - Merge worktree branches in the order from the plan, running tests after each.
8. **Gate.** Show the human one contact sheet or one demo per gate, with text and copy visible. Wait for an explicit "go" before any expensive or irreversible step.
9. **Failures:**
   - A failed or partial agent gets **resumed** with its context, not restarted. Claude subagents can be resumed by agent ID, and `maxTurns` marks partial output.
   - Retry at most once with a sharper brief that names the failure. Then the lead takes it over or splits it.
   - API errors such as rate limits end a subagent without a result: re-run that one task only.
   - Log each failure and its fix in MEMORY.md.
10. **Save as you go.** Numbered copies after every change (`<unit>_07.<ext>`). Keep the real working file under its real name. Update MEMORY.md after each phase.

## Quality bar

- [ ] The contract existed before the first spawn (file timestamps or MEMORY.md log)
- [ ] Every brief has: goal, read list, write list, ruled-out list, deliverable, self-check, report format
- [ ] No two concurrent agents wrote the same file or branch
- [ ] Heavy concurrent jobs per machine ≤ 1 (or the measured safe number). Load was checked during the phase.
- [ ] Every unit returned a proof file and the result of its self-check
- [ ] One reviewer checked the batch against the contract, and its findings were fixed or logged
- [ ] The merge left no duplicates (searched for `.001`, duplicate names and duplicate dependencies), and the full check passes after the merge
- [ ] The human approved each gate before any expensive or irreversible step
- [ ] MEMORY.md shows phase status, failures and next steps

## Common mistakes

| Mistake | Why it happens | Fix |
|---|---|---|
| Fanning out with no contract | Speed pressure | Units don't fit (scale, names, origins). Ten minutes of contract saves hours of rework. |
| Briefs that assume the agent saw the chat | The lead forgets that subagents start fresh | Put the paths, decisions and errors in the brief itself. Forks are the only subagents that inherit context. |
| Vague briefs → duplicated work | No boundaries | Say what is ruled out and who owns the neighbouring units. |
| Too many heavy agents on one machine | Agents are cheap, CPUs aren't | Cap heavy jobs, offload previews, and measure the load. |
| Each agent reviews only itself | Self-review is easy to wire | Add one batch reviewer for cross-unit consistency. |
| Merge creates duplicates (`.001` materials, two `Button`s) | Each unit carried its own copy | Use the shared module, then an explicit dedupe step, then re-test. |
| Restarting failed agents from scratch | Easier than resuming | Resume with context, or give a sharper brief once. Then split the task. |
| Agents driving the user's open app | The GUI tools are available | Headless only. The user's session isn't a test bench. |
| Expensive run before the gate | "It's probably fine" | Gates are tasks with dependencies. No go, no run. |
| Unbounded spawning | The model delegates eagerly | Set depth, concurrency and spend caps (see `references/runtimes.md`). |

## Verify before done

1. Paste the phase board: each task, its status, its proof path and its self-check result.
2. Show the reviewer's findings and how each was handled.
3. Show the dedupe evidence, for example a search for `.001`, duplicate exports or duplicate dependencies returning nothing, and the full test or render check passing after the merge.
4. Show the load evidence for heavy phases (load average or GPU samples during the run).
5. The human's gate approval is quoted in MEMORY.md.

## Handover

- Merged output, plus proofs per unit in `review/`
- MEMORY.md: phases done, failures and fixes, next steps
- If worktrees were used: `git worktree list`, which branches merged, and which worktrees can be removed (ask before removing)
- A short report: what was built in parallel, wall time, what the human must still check (audio by ear, final taste)

## Examples

1. "Use parallel agents to build the 8 scenes from SHOTS.md." → 4 agents × 2 scenes, each in its own file with handles, one reviewer, a merge with material dedupe, then a contact sheet for gate G2.
2. "Fan out a security audit of the monorepo." → 5 read-only subagents (one per service), one consolidating reviewer, and a single findings report.
3. "Spin up Codex and Claude on separate worktrees for the API and the UI." → Two worktrees and branches, briefs pointing to `INTERFACES.md`, merge in order with tests after each.
4. "The subagent run failed halfway; recover it." → Resume the partial agents by ID, re-run only the failed unit with a sharper brief, and log it in MEMORY.md.

## References

- `references/briefs.md`: brief template, reviewer brief, report format, phase board.
- `references/runtimes.md`: Claude Code subagents, Agent SDK, Codex subagents and git worktrees, with verified limits and flags.
- `references/sources.md`: sources.
- Related skills: `agentic-planner`, `multi-machine-compute`, `batch-design-variants`, `agent-memory-handover`.
