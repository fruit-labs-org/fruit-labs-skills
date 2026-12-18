# Templates

Copy, then fill from evidence in the repo. Delete any line you can't make true.

## MEMORY.md

```markdown
# Project memory
_Last updated: YYYY-MM-DD by <agent>_

## Current goal
One or two lines: what we're building right now and why.

## In progress
- [ ] The task being worked on, with the file(s) involved and how far it got

## Next steps
1. Concrete next action a fresh agent can start immediately

## Decisions
- YYYY-MM-DD: Chose X over Y because Z

## Open questions / blockers
- Waiting on the user for ...

## Log
- YYYY-MM-DD: Short line per finished piece of work
```

Rules:
- Stay under about 150 lines. Rewrite rather than append.
- No secrets. Name the env var and where it lives.
- `<agent>` is the tool name (claude-code, codex, cursor, gemini, opencode), so the next reader knows whose context produced it.

### A good "Next steps" vs a bad one

| Bad | Good |
|---|---|
| Continue the API work | Run `pnpm test api/orders`. 2 tests fail on rounding in `orders/total.ts:41`. Fix them with integer cents. |
| Fix deploy | Deploy fails at the `migrate` step: missing `DATABASE_URL` in the staging env. Ask the user to add it, then rerun `make deploy-staging`. |
| Look into performance | Profile `/search` with `npm run bench:search`. The target is p95 < 300 ms (currently 820 ms). Suspect the N+1 in `search/repo.ts`. |

Test: could a stranger run item 1 without asking anything? If not, rewrite it.

## AGENTS.md (project)

```markdown
# <project> (agent facts)

## Stack
- <language/runtime + version>, <framework + version>, <database>, <hosting>

## Commands
- Install: `<cmd>`
- Dev: `<cmd>` → http://localhost:<port>
- Test: `<cmd>` (single test: `<cmd> path/to/test`)
- Lint/format: `<cmd>`
- Build: `<cmd>`
- Deploy: `<cmd or "push to <branch> redeploys">` (needs approval)

## Layout
- `src/...`: what lives where (5–10 lines)

## Conventions
- Branches, commit style, naming, where tests go

## Gotchas
- <thing that cost time once, and the fix>

## Secrets
- `<ENV_VAR_NAME>` in `.env.local` / host env. Never commit.

## Memory
- Read `MEMORY.md` at session start. Update it after every meaningful step.
```

## CLAUDE.md

```markdown
@AGENTS.md
```

If CLAUDE.md already has content, put `@AGENTS.md` on the first line and keep the rest.

## HANDOFF.md (large multi-session efforts)

```markdown
# Handoff: <effort name>
_Last updated: YYYY-MM-DD by <agent>_

## Goal and definition of done
- ...

## Streams
| Stream | Worktree / branch | Owner agent | Status | Next action | Merge order |
|---|---|---|---|---|---|
| api | ../<project>-api / ai/api | agent A | tests green | open PR | 1 |
| ui  | ../<project>-ui / ai/ui   | agent B | 60% | finish cart page | 2 |

## Contracts shared by all streams
- Interfaces: `docs/INTERFACES.md`; the spec is in `docs/SPEC.md`

## Rules
- Each stream edits only its own folders. Shared files change only through the lead.
- Each stream updates its row here and its section in MEMORY.md after every step.
```

## Global rules file (`~/.config/ai-agents/AGENTS.md`)

Keep this file short. It holds rules that apply to every project:
- read and update the project memory
- never put secrets in files
- show UI changes locally before any push or deploy
- deploy reports as a plain bulleted list (what, where, version, what's left), never a table
- ask before deleting; delete only an explicit list of paths

Then link it into each tool:
```bash
mkdir -p ~/.config/ai-agents
# Claude Code: import from the user-level CLAUDE.md
grep -qxF '@~/.config/ai-agents/AGENTS.md' ~/.claude/CLAUDE.md 2>/dev/null \
  || printf '@~/.config/ai-agents/AGENTS.md\n' >> ~/.claude/CLAUDE.md
# Codex: symlink (check first that no real file would be replaced)
[ -e ~/.codex/AGENTS.md ] && [ ! -L ~/.codex/AGENTS.md ] && echo "exists: merge it by hand first" \
  || ln -sfn ~/.config/ai-agents/AGENTS.md ~/.codex/AGENTS.md
```
For other tools, look up the current global-rules path in that tool's docs before linking.

## What goes where

| Fact | Where |
|---|---|
| "Use pnpm, tests via `pnpm test`" | repo `AGENTS.md` |
| "Checkout dedupe is 60% done, next is X" | repo `MEMORY.md` |
| "The user prefers bullet lists to tables in reports" | global rules file or the tool's private memory |
| "The user has two cloud accounts; confirm which one before writing" | private memory (about the user) |
| API key value | nowhere. Store the env var name only. |
