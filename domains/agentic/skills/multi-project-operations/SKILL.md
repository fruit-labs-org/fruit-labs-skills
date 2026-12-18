---
name: multi-project-operations
description: Run many projects at once (10 to 100 repos) with AI agents without losing track - per-repo AGENTS.md and MEMORY.md, a generated portfolio status board (PORTFOLIO.md or CSV) showing status, last update, next step, blocker and owner agent, a daily triage cadence, stale-project detection, and cold resumes after crashes, usage limits or account switches. Use when the user asks "what's the status of all my projects", "which repos are stuck", "make a portfolio board", "I have too many projects", "resume where I left off", or wants a weekly or daily review across repos.
license: MIT
metadata:
  author: Fruit Labs
  domain: agentic
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Multi-project operations

You get one board that tells the truth about every project, built from each repo's own `MEMORY.md`. You also get a routine that keeps that truth current while agents and accounts rotate. The standard: in under five minutes, the user can see which projects are blocked on them, which are stale, and what each agent will do next. Any project can be resumed cold by any agent. The method comes from running dozens of concurrent repos across several coding agents and accounts.

## Intake

1. **Where do the repos live?** Default: one root such as `/path/to/projects`, scanned 3 levels deep.
2. **When is a project stale?** Default: 14 days since `_Last updated`. Use 7 for client work with deadlines.
3. **Where does the board go?** Default: print to the screen. Write `PORTFOLIO.md` at the root only if asked (`--out`, and never overwrite without `--force`).
4. **What triage cadence?** Default: a short daily pass on BLOCKED and ACTIVE projects, and a weekly full pass over everything.
5. **Who are the owner agents?** Default: whatever `by <agent>` says in each MEMORY.md header. No separate roster.

## Output levels

| Level | You produce |
|---|---|
| quick | The board printed once, with the top 5 actions for the user |
| standard (default) | Board + triage notes. Missing `MEMORY.md`/`AGENTS.md` files are created for active repos, and blockers are turned into questions for the user. |
| detailed | standard + `PORTFOLIO.md`/CSV written on request, stale projects reviewed (archive, revive or hand off), and the cadence written into the global rules file |
| expert | detailed + a scheduled weekly board, a WIP limit per agent, and portfolio-level decisions logged (what to stop) |

Audience switch: **beginner** explains each status in one line. **pro** gives the board plus actions. **client-ready** filters to one client's repos, drops internal notes, and sends the bullets "done / next / needs you".

## Workflow

1. **Every repo carries its own state.** Each has `AGENTS.md` (permanent facts), `MEMORY.md` (goal, in progress, next steps, decisions, open questions, log) and `CLAUDE.md` = `@AGENTS.md`. Agents update MEMORY.md after every meaningful step. See `agent-memory-handover` for the templates.
2. **Generate the board.** Read-only by default:
   ```bash
   python3 scripts/portfolio_status.py /path/to/projects --stale-days 14
   python3 scripts/portfolio_status.py /path/to/projects --format csv > /tmp/board.csv
   python3 scripts/portfolio_status.py /path/to/projects --out /path/to/projects/PORTFOLIO.md   # add --force to replace
   ```
   Statuses are sorted by urgency:
   - `BLOCKED`: has open questions or blockers
   - `NO-DATE`: no `_Last updated` line
   - `STALE`: older than the threshold
   - `NO-NEXT`: Next steps is empty
   - `ACTIVE`: unchecked in-progress items
   - `READY`: has a next step and nothing in flight

   The scanner skips `node_modules`, `.git` and symlinked folders, and treats the first MEMORY.md on a path as the project.
3. **Triage in this order** (daily, about 10 minutes):
   1. **BLOCKED:** turn each blocker into one yes/no or pick-one question for the user, and batch them in one message.
   2. **NO-DATE / NO-NEXT:** open the repo, rewrite MEMORY.md from `git log -10 --oneline` and the code, then set a concrete Next step.
   3. **ACTIVE:** check that an agent actually owns each one. If the last update is more than 2 days old, the work died with a session, so resume it.
   4. **STALE:** decide archive, revive or hand off, and log the decision in that repo's MEMORY.md.
4. **Resume cold** (after a crash, limit or account switch): open the repo and read AGENTS.md and MEMORY.md. Then:
   - Run `git status` and `git log -5`, and compare with "In progress". Uncommitted changes that aren't described there come first: describe them in MEMORY.md before touching anything.
   - Run the test command from AGENTS.md to get a baseline, then do Next steps item 1.
5. **Limit work in progress.** At most 2–3 ACTIVE projects per agent session and one heavy job per machine (see `multi-machine-compute`). Parallel projects stall when they fight for the same context, CPU or user attention.
6. **Write back.** Each repo's MEMORY.md is the source. PORTFOLIO.md is generated, so never hand-edit it: fix the repo's MEMORY.md and regenerate.
7. **Weekly:**
   - Run the full board.
   - List projects with no update in 14+ days and ask the user one batch question about them: archive, revive or pause.
   - Rewrite any MEMORY.md over 150 lines (the board flags them).

## Quality bar

- [ ] Every project on the board has a date, a goal and a Next step (no `NO-DATE` or `NO-NEXT` rows after triage)
- [ ] Every BLOCKED row has become a question sent to the user, or an action the agent can do itself
- [ ] No ACTIVE row is older than 2 days without an explanation in its MEMORY.md
- [ ] The board was regenerated from the repos today, not edited by hand
- [ ] Each stale project has a logged decision (archive, revive or pause)
- [ ] No MEMORY.md over 150 lines
- [ ] Nothing was written outside the user's requested output path, and no file was overwritten without `--force`
- [ ] No secrets or personal data in the board (it only copies MEMORY.md lines, so keep those clean)

## Common mistakes

| Mistake | Why it happens | Fix |
|---|---|---|
| Keeping a hand-maintained status sheet | It feels faster than updating repos | It's wrong within a day. Generate the board from MEMORY.md every time. |
| Treating "ACTIVE" as "someone is working on it" | The checkbox stayed unchecked after the session died | Check the date. An ACTIVE row older than 2 days means a crashed or abandoned session. |
| Resuming without `git status` | Trusting MEMORY.md blindly | Uncommitted changes that MEMORY.md doesn't mention are the crash residue. Understand them first. |
| Asking the user 15 separate questions across the day | Each blocker is found separately | Batch blockers into one triage message with defaults ("I'll do X unless you say otherwise"). |
| Starting every project in parallel | Agents are cheap | The user's review time and machine capacity are not. Cap ACTIVE per agent. |
| Scanning `node_modules` or vendored repos | A naive recursive scan | The script skips heavy folders and symlinks, and stops descending at a project's MEMORY.md. |
| Overwriting PORTFOLIO.md that someone annotated | It was treated as a document | It's generated output. Keep notes in the repos. The script refuses to overwrite without `--force`. |
| Stale repos silently rotting | Nobody owns "stop" decisions | The weekly pass forces a decision per stale repo, logged in its MEMORY.md. |

## Verify before done

1. Run the board and paste it. Show the summary line (`BLOCKED n, STALE n, ...`).
2. For each repo you touched, run `python3 ../agent-memory-handover/scripts/memory_lint.py <repo>`. It must have no errors.
3. Regenerate the board after triage. BLOCKED rows should be resolved or converted to questions, and NO-DATE/NO-NEXT should be zero.
4. If `--out` was used, `head -5 PORTFOLIO.md` shows today's generated date.

## Handover

- The board (pasted, or `PORTFOLIO.md`/CSV if requested)
- One batched message of questions for the user, each with a recommended default
- Per repo: an updated MEMORY.md (date, Next step, decisions logged)
- A short list: the 3–5 projects that move next, with the agent or session that owns each

## Examples

1. "What's the status of everything in my projects folder?" → The board with statuses, then the top actions: which blockers need the user, which projects are stale.
2. "I ran out of Claude usage mid-way on three repos; continue in Codex." → For each repo: read the memory, check `git status`, describe any uncommitted work, run the tests, then do Next step 1. Each MEMORY.md is updated.
3. "Make me a weekly portfolio report I can share." → CSV + `PORTFOLIO.md` (with `--out`), a stale-project decision list, and a client-ready summary per client.
4. "Which projects haven't moved in two weeks?" → `--stale-days 14` board filtered to STALE, with an archive/revive/pause recommendation for each.

## References

- `scripts/portfolio_status.py`: board generator (stdlib only, read-only unless `--out`). Sample input and output: `examples/MEMORY.sample.md`, `examples/PORTFOLIO.sample.md`, `examples/portfolio.sample.csv`.
- `references/triage.md`: the triage playbook, question templates, cold-resume checklist and WIP rules.
- `references/sources.md`: sources.
- Related skills: `agent-memory-handover` (file templates and lint), `multi-agent-orchestration` (parallel agents inside one project).
