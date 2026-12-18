# Sources (checked 2026-12-18)

- Anthropic engineering, "How we built our multi-agent research system". Delegation briefs need an objective, an output format, tool and source guidance, and clear boundaries. Effort is scaled to complexity (1 agent for simple tasks, 2–4 for comparisons, 10+ for complex ones). Plans are saved to memory because long contexts get truncated. https://www.anthropic.com/engineering/multi-agent-research-system
- Claude Code subagents: fresh context per subagent, with only the final summary returned, so briefs must carry paths and decisions. https://code.claude.com/docs/en/sub-agents
- Claude Agent SDK subagents: AgentDefinition fields, parallel subagents, what subagents inherit. https://code.claude.com/docs/en/agent-sdk/subagents
- AGENTS.md convention for shared agent instructions. https://agents.md/
- Proven practice: a multi-agent 3D product film (contract first, about 6 agents in phase 1 and 4 agents × 2 units in phase 2, review gates, dedupe at merge). Anonymised.

## How `check_tasks.py` was tested
- `examples/TASKS.sample.md`: OK, 9 tasks, 5 waves, max width 4 (exit 0).
- A broken table caught all 7 seeded problems (exit 1): a duplicate ID, a missing owner, missing acceptance, an XL size, an unknown dependency, a 2-task cycle, and a same-wave file clash. A missing file exits 2.
