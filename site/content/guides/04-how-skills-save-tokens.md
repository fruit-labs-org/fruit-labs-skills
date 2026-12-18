---
title: How skills save tokens
description: Progressive loading means the agent reads only what the current step needs.
---

# How skills save tokens

Pasting a long guide into every chat costs tokens on every message. Skills load in layers instead (progressive disclosure):

| Layer | What the agent reads | When |
|---|---|---|
| 1. Metadata | Each skill's `name` and `description`, a few lines per skill | At the start of every session |
| 2. `SKILL.md` | The method: intake, levels, workflow, quality bar (≤ 300 lines in this library) | Only when your task matches the description |
| 3. `references/` | Deep detail such as standards, settings tables and sources | Only when a step needs it |
| 4. `scripts/` | Helpers the agent runs; their code doesn't need to enter the context at all | Only when a step runs them |

So installing the full library costs roughly one short description per skill until you use one.

## How this library keeps it lean

- Essentials in `SKILL.md`; depth in `references/`.
- Checklists and templates instead of prose.
- Scripts for repeatable work, so the agent runs a command instead of writing long code.
- Descriptions name the real trigger phrases, so the right skill loads the first time.

## Tips

- Install per project when a repo needs only a few skills.
- Pick `quick` level for small tasks: it skips optional references.
- Use the `fruit-labs` router skill for multi-field jobs: it picks and chains the right skills so you don't load them all.
