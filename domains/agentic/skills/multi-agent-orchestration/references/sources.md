# Sources (checked 2026-12-18)

- Claude Code subagents: file format, frontmatter, fresh context, nesting depth 3, at least 20 concurrent, built-ins. https://code.claude.com/docs/en/sub-agents
- Claude Agent SDK subagents: AgentDefinition, background default, resume by agentId, depth, concurrency and spend caps, the Workflow tool for large fan-outs. https://code.claude.com/docs/en/agent-sdk/subagents
- Claude Code worktrees: `--worktree`, `isolation: worktree`, `.worktreeinclude`, `worktree.baseRef`, cleanup sweep. https://code.claude.com/docs/en/worktrees
- Codex subagents: built-in agents, custom TOML agents, `[agents]` settings, sandbox inheritance. https://learn.chatgpt.com/docs/agent-configuration/subagents (formerly developers.openai.com/codex/subagents)
- Git worktree reference: add, list, remove, prune, lock, and the one-branch-one-worktree rule. https://git-scm.com/docs/git-worktree
- Anthropic engineering, "How we built our multi-agent research system": brief contents, effort scaling, about 15× tokens, resume instead of restart, small-sample evaluation. https://www.anthropic.com/engineering/multi-agent-research-system
- Proven practice: a 60 s 3D product film built by about 6 then 4 parallel agents in about 26 minutes, with contract first, review gates, a load problem with 6 concurrent previews, a material dedupe after merge, and audio checked by a human. Anonymised.

Not verified: Codex's numeric default for concurrent threads (the docs say Codex chooses it). Codex's worktree support wasn't covered by the page read.
