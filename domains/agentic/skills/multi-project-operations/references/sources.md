# Sources (checked 2026-12-18)

- AGENTS.md open format (per-repo agent instructions, read by many coding agents). https://agents.md/
- Claude Code memory and the `@AGENTS.md` import. https://code.claude.com/docs/en/memory
- Codex AGENTS.md discovery and the 32 KiB project-doc limit. https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Git worktree (one checkout per parallel stream). https://git-scm.com/docs/git-worktree
- Claude Code worktrees and resuming sessions. https://code.claude.com/docs/en/worktrees
- Proven practice: dozens of concurrent repos run by several coding agents across accounts, each with AGENTS.md and MEMORY.md, resumed cold after usage limits. The method is anonymised here.

## How `portfolio_status.py` was tested
- A sample tree with 6 projects (active, blocked, stale, no-next, ready, no-date), plus a decoy MEMORY.md inside `node_modules` and a symlink to another project.
- Results: 6 rows, the decoy and the symlink were skipped, `--format csv` works, `--out` writes, a second `--out` without `--force` refuses (exit 2), `--force` overwrites, and a bad root exits 2.
- Python 3.9, standard library only. `python3 -m py_compile` passes.
