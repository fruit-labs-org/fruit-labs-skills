# Runtimes: verified facts (2026-12-18)

Re-check the docs before relying on a default. These change between releases.

## Claude Code subagents
- Defined as Markdown files with YAML frontmatter in `.claude/agents/` (project) or `~/.claude/agents/` (user). A `--agents` JSON flag works per session, plugins can ship agents, and managed settings have the highest priority.
- Required frontmatter: `name`, `description`. Useful optional fields:
  - `tools` / `disallowedTools`
  - `model` (`sonnet`, `opus`, `haiku`, `fable`, a full ID, or `inherit`)
  - `isolation: worktree`, `background: true`, `permissionMode`, `maxTurns` (output is marked partial at the limit)
  - `skills`, `mcpServers`, `memory`, `effort`
- Each subagent starts with a **fresh context**. Only its final report returns to the parent. Forks are the exception: they inherit the conversation.
- Nesting: subagents can spawn subagents up to **3 layers** by default (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`; set it to `1` to disable).
- Concurrency: **at least 20** at once by default (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`). At the limit you get `Concurrent subagent limit reached`.
- Built-ins include Explore (read-only search), Plan (no edits), and general-purpose.
- Subagents run in the background by default. The tool returns `async_launched`, and the report arrives later.

## Claude Agent SDK
- Use `agents={name: AgentDefinition(description=..., prompt=..., tools=[...], model=...)}` in `query()` options. Include `Agent` in `allowed_tools` to auto-approve delegation.
- Other fields include `disallowedTools`, `skills`, `memory`, `mcpServers`, `maxTurns`, `background`, `effort` and `permissionMode`. Some fields are TypeScript-only, so check the reference.
- Caps: depth and concurrency through the env vars above, passed in `env`. Spend through `max_budget_usd` / `maxBudgetUsd`. At the cap you get `Budget limit reached`, and the turn ends with `error_max_budget_usd`.
- Resume a subagent: capture `session_id`, parse `agentId` from the Agent tool result, then query again with `resume=session_id`.
- An API error such as a rate limit ends the subagent early and is never delivered as its result. Re-run that task.
- For dozens to hundreds of agents, the docs point to the `Workflow` tool (orchestration as a script) rather than turn-by-turn delegation.

## Claude Code worktrees
- `claude --worktree <name>` (or `-w`) creates `.claude/worktrees/<name>/` on branch `worktree-<name>`. Add `.claude/worktrees/` to `.gitignore`.
- Subagents with `isolation: worktree` get their own worktree. A clean worktree with no new commits can be removed automatically. Worktrees with changes stay until the periodic sweep.
- `.worktreeinclude` (gitignore syntax) copies gitignored files such as `.env` into new worktrees.
- `worktree.baseRef`: `"fresh"` (the default branch, the default) or `"head"` (your current work). Use `"head"` when agents must build on unpushed work.
- Gitignored files are not counted as "work" on exit or sweep. Copy them out before removing a worktree.

## Codex subagents
- Enabled by default in current releases. Ask for them directly, or instruct delegation in AGENTS.md or skills. `/subagents` in the CLI switches between threads.
- Built-in agents are `default`, `worker` and `explorer`. Custom agents are TOML files in `~/.codex/agents/` or `.codex/agents/`, with required `name`, `description` and `developer_instructions`.
- `[agents]` config:
  - `max_concurrent_threads_per_session` (`max_threads` is the legacy alias). The default is chosen by Codex.
  - `default_subagent_model`, `default_subagent_reasoning_effort`
- Subagents inherit the parent's sandbox and approval settings. Custom agent files can't override those.

## Git worktree (any tool)
```bash
git worktree add ../<project>-api -b ai/api        # new branch in a sibling folder
git worktree list                                   # see all; --porcelain for scripts
git worktree remove ../<project>-api                # only clean trees; ask before --force
git worktree prune -n -v                            # dry run of stale metadata cleanup
```
- A branch can be checked out in only one worktree at a time.
- Prefer `git worktree remove` to deleting the folder by hand.
- Locked worktrees are never pruned.
