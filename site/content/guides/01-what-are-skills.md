---
title: What skills are, and how they make an AI powerful
description: A skill is a folder of expert instructions an AI agent loads only when your task needs it.
---

# What skills are

A **skill** is a folder with one required file, `SKILL.md`. That file starts with a short frontmatter block (a name and a description of when to use it), followed by the method an expert would follow: the questions to ask, the steps, the exact commands, the quality bar, and how to check the result. Optional `references/`, `scripts/` and `examples/` folders hold the deep detail.

Skills follow the open [Agent Skills format](https://agentskills.io/specification), so the same folder works in Claude Code, Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot and any agent that reads `SKILL.md`.

## Why they make an AI better at real work

A general model knows a lot but has no fixed method. Ask twice and you get two different processes, and it skips the boring checks a senior professional never skips. A skill fixes that:

- **A proven method.** Steps that worked on real paid jobs (level `proven`) or that come from careful research (level `starter`).
- **The right questions first.** An intake with recommended defaults, so the agent asks only what changes the result.
- **A real quality bar.** Checklists mapped to standards such as WCAG 2.2 AA, Core Web Vitals, store review rules or loudness targets.
- **Proof before "done".** Every skill ends with a self-test the agent must run and show you.
- **Known pitfalls.** The mistakes that cost real time, with the fix.

## How an agent uses a skill

1. At the start of a session the agent reads only each skill's name and description.
2. When your request matches a description, it opens that `SKILL.md`.
3. It reads a reference file or runs a script only when a step needs it.

That's why you can install hundreds of skills without slowing anything down. See [how skills save tokens](/guides/how-skills-save-tokens/).

## Where to go next

- [Install skills](/guides/installing/) for your agent, globally or for one project.
- Learn the [output levels and intake](/guides/output-levels-and-intake/).
- [Browse the domains](/domains/).
