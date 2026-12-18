---
title: Running many projects with agents
description: Keep every project resumable by any agent, on any account, at any time.
---

# Running many projects with agents

When you run several projects with several agents (and switch accounts or tools when limits hit), the hard part is continuity. These habits keep every project resumable.

## Keep project memory in the repo

| File | What goes in it | Changes |
|---|---|---|
| `AGENTS.md` | Permanent facts: stack, install, run, test, deploy, layout, conventions, gotchas | Rarely |
| `MEMORY.md` | Where the work stands: goal, in progress, next steps, decisions and why, open questions | All the time |
| `CLAUDE.md` | One line, `@AGENTS.md`, so Claude Code loads the same rules | Never |

- Every agent reads `AGENTS.md` and `MEMORY.md` before doing anything.
- Update `MEMORY.md` after every meaningful step, not just at the end: sessions can stop without warning.
- Keep it short and true. Rewrite rather than append forever.
- Never put secrets in these files; name the env var instead.

The [project templates](/guides/templates/) ship with these files ready to fill in.

## Run agents in parallel safely

1. **Write the shared contract first**: names, folders, interfaces, the definition of done. Parallel agents drift without it.
2. **One agent, one folder.** Give each agent its own folder or git worktree and tell it not to touch others.
3. **Review gates.** Check the output at fixed points (plan, first result, final) before spending more time.
4. **Verify, don't trust.** Ask for proof: test output, screenshots, rendered frames.

## Install skills per project

Install the skills a project depends on at **project scope** and commit them, so every agent and teammate uses the same version. Keep your personal toolbox global. See [Installing](/guides/installing/).
