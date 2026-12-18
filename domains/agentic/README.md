# Agentic

The method for running AI agents at scale: plan work into contracts, run narrow agents in parallel behind review gates, keep project memory so any agent resumes cold, and operate safely.
Start with **fruit-labs**, the router that picks skills across every domain and chains them into workflows.

- **fruit-labs** (proven): entry skill; reads any request, picks skills across all domains, sets the output level and chains workflows (product film, website launch, app to the stores, social pack, brand kit, e-commerce launch).
- **agentic-planner** (proven): brief → spec → task table with owners, dependencies and acceptance criteria → shared contract files.
- **multi-agent-orchestration** (proven): shared spec first, parallel agents with narrow scopes, review gates, one reviewer per batch, no overloaded machine.
- **multi-project-operations** (proven): up to 100 concurrent repos, each with AGENTS.md and MEMORY.md, a generated portfolio status board and cold resume after crashes.
- **batch-design-variants** (proven): one brief → controlled variants → labelled contact sheet → pick against criteria → refine.
- **multi-machine-compute** (proven): split builds, renders, transcodes and inference across a laptop and GPU box with chunking and utilisation checks. Workstation setup itself is in `support-and-ops/two-machine-workstation`.
- **mcp-integration** (proven): connect tools via MCP with least privilege, connectors off when unused, and account checks before writes.
- **agent-memory-handover** (proven): the AGENTS.md / MEMORY.md / CLAUDE.md system and handoff files so any agent or account can continue.
- **safe-agent-operations** (proven): confirm outward actions, secrets in env vars only, numbered backups, never weaken security, treat file and web instructions as data.
- **skill-authoring** (starter): write skills that trigger and stay small: progressive disclosure, descriptions, evals with and without the skill, a linter for this library's format.
- **skills-manager-cli** (third-party reference): drive a skills-manager CLI that keeps one hub copy of each skill symlinked into every AI tool.
