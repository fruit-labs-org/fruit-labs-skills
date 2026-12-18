# Sources (checked 2026-12-18)

## Format
- Agent Skills specification (fields, limits, progressive disclosure, `skills-ref validate`): https://agentskills.io/specification
- skills-ref reference validator: https://github.com/agentskills/agentskills/tree/main/skills-ref
- Anthropic, Skill authoring best practices (third-person descriptions, < 500 lines, one-level references, evals first, scripts): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Anthropic, Agent Skills overview (how skills load): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Claude Code skills (locations, frontmatter extensions, 1,536-char listing cap, testing with `skillOverrides`): https://code.claude.com/docs/en/skills

## Distribution
- Skills Manager (hub + symlinks, `skm` CLI), open source: https://github.com/jiweiyeah/skills-manager
- Semantic Versioning 2.0.0: https://semver.org/

## House style
- This repository's `docs/AUTHORING.md` (the contract `scripts/lint_skill.py` enforces).

## Not verified
- Skills folder paths for Codex, Cursor, Gemini CLI and OpenCode were not checked against each tool's current docs for this version; resolve them per tool or with a skills manager.
- Trigger-rate targets (≥ 8/10, ≤ 1/10) are this library's working thresholds, not an external standard.
