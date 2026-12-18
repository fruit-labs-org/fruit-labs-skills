---
name: agent-memory-handover
description: Set up and maintain project memory that any coding agent can resume from cold - AGENTS.md for permanent facts, MEMORY.md for where the work stands, CLAUDE.md importing AGENTS.md, one global rules file shared by every tool, and a HANDOFF file for big multi-session efforts. Use when the user switches between Claude Code, Codex, Cursor, Gemini or OpenCode, hits usage limits or changes accounts, asks to "save progress", "write a handoff", "set up AGENTS.md", "make this resumable", "remember where we are", or when a session must survive a crash.
license: MIT
metadata:
  author: Fruit Labs
  domain: agentic
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Agent memory and handover

You get a project whose state lives in plain files at the repo root, so any agent on any account can pick up exactly where the last one stopped. The standard: a new agent that reads only `AGENTS.md` and `MEMORY.md` can start the next real step within two minutes, without asking the user what was going on. This system is used daily across many repos where work moves between Claude Code, Codex, Cursor, OpenCode and Gemini whenever a usage limit runs out.

## Intake

Ask only what the repo doesn't already answer.

1. **Which agents touch this repo?** Default: assume all of them (Claude Code, Codex, Cursor, Gemini, OpenCode). Write the files to the open `AGENTS.md` convention, plus a one-line `CLAUDE.md`.
2. **Are the memory files committed?** Default: yes, committed with the code. Exception: client repos where agent files must stay out. Then use `.git/info/exclude`, not `.gitignore`, so nothing leaks into the client's history.
3. **Is this a big multi-session effort (an overhaul, a migration, more than 3 sessions)?** Default: no. If yes, add `HANDOFF.md` (or `OVERHAUL.md`) and work in one git worktree per stream.
4. **Is there a global rules file?** Default: create one, `~/.config/ai-agents/AGENTS.md`, and link it into each tool (see Workflow step 6).
5. **Anything private?** Default: facts about the user (preferences, accounts) go to the tool's private memory. Facts about the project go in the repo. Secrets go nowhere: record only the env var name and where it lives.

## Output levels

| Level | You produce |
|---|---|
| quick | `MEMORY.md` from the template plus `CLAUDE.md` = `@AGENTS.md`. Five minutes. |
| standard (default) | `AGENTS.md` filled from the repo (stack, commands, layout, gotchas), `MEMORY.md`, `CLAUDE.md`, and the lint passing |
| detailed | standard + global rules file linked into every tool + `HANDOFF.md` with streams, worktrees and owners |
| expert | detailed + a portfolio board across repos (see `multi-project-operations`), a cadence for rewriting MEMORY.md, and a private-vs-repo memory audit |

Audience switch: **beginner** adds one sentence of "why" under each file. **pro** keeps only the files. **client-ready** strips internal agent chatter from `MEMORY.md` and writes decisions as plain business reasons.

## Workflow

1. **Read before writing.** At session start, read `AGENTS.md` and `MEMORY.md` if they exist. Continue from "In progress" and "Next steps". Never redo finished work, and never re-ask questions that "Decisions" already answers.
2. **Create `AGENTS.md` from evidence.** Use `package.json`, `pyproject.toml`, `Makefile`, the README, CI files and `Dockerfile`. Include:
   - stack and versions
   - exact install, run, test, lint and deploy commands (in backticks, copy-pasteable)
   - folder layout
   - conventions (naming, branches, commit style)
   - gotchas (each one cost time once)
   - where secrets live, by env var name only

   Use the template in `references/templates.md`. Keep it under about 150 lines. Codex stops reading project docs at 32 KiB combined (`project_doc_max_bytes`).
3. **Create `MEMORY.md`** from the template: `_Last updated: YYYY-MM-DD by <agent>_`, then the sections Current goal, In progress, Next steps, Decisions (with the reason why), Open questions / blockers, and Log.
4. **Create `CLAUDE.md`** with exactly one line, `@AGENTS.md`. If `CLAUDE.md` already has content, keep it and add `@AGENTS.md` as the first line. Do this even though current Claude Code can read `AGENTS.md` natively. Claude reads `AGENTS.md` only when no `CLAUDE.md`/`CLAUDE.local.md` exists, and native reading needs a recent version. The import works in every case, and Claude Code doesn't load an imported `AGENTS.md` twice.
5. **Update `MEMORY.md` after every meaningful step**, not just at the end: a feature works, a bug is found, a decision is made, the plan changes. Sessions end without warning (usage limit, crash, account switch). To update well:
   - Tick the item, move it into Log as one line, and rewrite Next steps.
   - Rewrite rather than append. Collapse finished items, delete what's no longer true, and move lasting facts (commands, setup) into `AGENTS.md`.
6. **Share one global rules file across tools.** Keep `~/.config/ai-agents/AGENTS.md` as the single source:
   - **Claude Code:** add `@~/.config/ai-agents/AGENTS.md` as a line in `~/.claude/CLAUDE.md`. Imports nest up to 4 hops.
   - **Codex:** symlink `~/.codex/AGENTS.md` to the file. Codex reads `AGENTS.override.md` first, then `AGENTS.md`, in `CODEX_HOME`.
   - **Others:** symlink into each tool's global rules location, and check each tool's current docs for the path.

   Never copy the file: copies drift.
7. **Large efforts get a handoff file.** `HANDOFF.md` lists the streams. For each stream it records:
   - the branch or worktree (`git worktree add ../<project>-<stream> -b <stream>`)
   - the owner agent
   - status, the next action and the merge order

   Each stream also keeps its own short section in `MEMORY.md`, or a `MEMORY.md` in its worktree.
8. **Run the lint before you stop:** `python3 scripts/memory_lint.py /path/to/project`. Fix every ERROR. Then do the cold-start test: read only the two files and say the next command you would run. If you can't, rewrite Next steps.

## Quality bar

- [ ] `AGENTS.md` follows the agents.md convention: plain Markdown, with overview, commands, conventions, testing and security notes
- [ ] Every command in `AGENTS.md` was run once in this session, or is marked "unverified"
- [ ] `CLAUDE.md` contains a line that is exactly `@AGENTS.md`
- [ ] `MEMORY.md` has the `_Last updated: <date> by <agent>_` line and all 6 sections
- [ ] `MEMORY.md` is 150 lines or fewer, with finished work collapsed into Log
- [ ] Next steps item 1 names a file, command or check, and is startable with no questions asked
- [ ] Each decision has a date and a "because"
- [ ] No secrets, tokens, passwords, customer data or home-folder paths in any of the three files (the lint is clean)
- [ ] Global rules exist once and are linked or imported, never copied
- [ ] `memory_lint.py` exits 0

## Common mistakes

| Mistake | Why it happens | Fix |
|---|---|---|
| Updating MEMORY.md only at the end | It feels like paperwork mid-flow | Update after every step. The session that crashes is the one you didn't save. |
| Appending forever (600-line MEMORY.md) | Rewriting feels like losing history | Log gets one line per finished piece. Git keeps the history. Lasting facts move to AGENTS.md. |
| "Next: continue the refactor" | The writer still has the context in their head | Write "Next: run `pnpm test src/cart` and fix the 2 failing totals tests in `cart.test.ts`". |
| Project facts in the assistant's private memory | That memory is always loaded and feels convenient | Another tool or account can't see it. Project facts go in the repo, and only user facts stay private. |
| Copying global rules into every tool | Quick setup | Symlink or `@`-import one file. Copies drift within a week. |
| A `CLAUDE.local.md` silently stops Claude reading AGENTS.md | Native AGENTS.md reading turns off when any CLAUDE file exists | Keep `CLAUDE.md` = `@AGENTS.md`, which works in every configuration. |
| Secrets pasted "just for the next agent" | Convenience | Record `STRIPE_SECRET_KEY in .env.local / host env`. The lint catches common key shapes. |
| Two agents editing the same MEMORY.md on different branches | Parallel streams | One section per stream, or one MEMORY.md per worktree. Merge by rewriting, not by concatenating. |
| Claude's own auto-memory file confused with the repo's MEMORY.md | Same name | Claude Code's auto memory lives outside the repo, and loads its first 200 lines or 25 KB. The repo's `MEMORY.md` is read because AGENTS.md tells the agent to read it. |

## Verify before done

Show the output of each of these:
1. `python3 scripts/memory_lint.py /path/to/project` exits 0 (paste the output).
2. `head -3 CLAUDE.md MEMORY.md` shows the import line and the dated header.
3. The cold-start test: in a fresh session (or a subagent with no history), ask "read AGENTS.md and MEMORY.md, then tell me the exact next command". It must match your intended next step.
4. For the global setup: `ls -l ~/.codex/AGENTS.md` shows a symlink to the single file, and `~/.claude/CLAUDE.md` contains the `@` import.

## Handover

- `AGENTS.md`, `MEMORY.md`, `CLAUDE.md` (and `HANDOFF.md` if used), committed only if the user asks
- One paragraph for the user: what the next agent will do first, open questions waiting on them, and where secrets are expected (env var names)
- If global rules changed: the file path and the list of tools linked to it

## Examples

1. "I keep hitting limits and switching to Codex. Make this repo resumable." → AGENTS.md from the repo, MEMORY.md with today's state, CLAUDE.md import, lint clean, cold-start test shown.
2. "Write a handoff, I'm out of usage." → MEMORY.md rewritten in under 2 minutes: In progress with file and line, Next steps 1–3 concrete, open questions listed.
3. "Set up one rules file for Claude, Codex, Cursor and Gemini." → `~/.config/ai-agents/AGENTS.md` plus an import or symlink per tool, verified with `ls -l`, and no copies.
4. "We're starting a 3-week overhaul with parallel streams." → HANDOFF.md with streams, worktrees, owners and merge order, plus a MEMORY.md section per stream.

## References

- `references/templates.md`: AGENTS.md, MEMORY.md, CLAUDE.md, HANDOFF.md and global-rules templates. Read when creating files.
- `references/tool-loading.md`: how Claude Code, Codex and others discover these files, with size limits and precedence. Read when a tool ignores the rules.
- `references/sources.md`: official docs used, with URLs.
- `scripts/memory_lint.py`: read-only checker for the three files.
