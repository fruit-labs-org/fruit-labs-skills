---
title: Installing skills (global vs project)
description: Where each agent looks for skills, and when to install for your whole account or for one repository.
---

# Installing skills

The fastest way is the [installer](/install/): pick skills, your agent and a scope, then copy a prompt or a one-line command.

## Global or project?

| | Global (user-level) | Project (this repo only) |
|---|---|---|
| Where | A folder in your home directory | A folder at the root of the repository |
| Who gets it | You, in every project | Everyone who clones the repo |
| Use it for | Skills you use everywhere (the `fruit-labs` router, writing, DevOps) | Skills the project depends on (its stack, its deploy) |
| Versioning | You update it by hand | Committed with the code, reviewed in pull requests |

Rule of thumb: install **globally** for your own toolbox, and per **project** when a team should share the exact same version. Most agents load both; when the same skill is in both, the agent's own precedence rules decide.

## Skills folders per agent

{{agents-table}}

"Also reads" lists other folders the agent's docs say it loads. The shared `~/.agents/skills` folder is read by most agents but **not** by Claude Code, so if you use Claude Code too, install there as well.

## Four ways to install

1. **Copy-paste prompt (recommended).** Your agent downloads the archive, takes only the folders you picked, checks every file's sha256 against [skills.json](/skills.json), shows you the file list and asks before writing. It never overwrites a skill you already have without asking.
2. **One-line command.** `curl` + `tar` on macOS and Linux, PowerShell on Windows. It extracts only the folders you picked and keeps existing files (`tar -k`). An optional checksum command is shown next to it.
3. **Zip per domain** from the latest GitHub release.
4. **Claude Code plugin:** `/plugin marketplace add fruit-labs-org/fruit-labs-skills`, then `/plugin install <domain>@fruit-labs-skills`.

The installer also gives you prompts to **update**, **list** and **uninstall** skills.
