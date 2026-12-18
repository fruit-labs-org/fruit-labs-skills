# Project skills

Claude Code loads skills from `.claude/skills/<skill-name>/SKILL.md` in this project. Project skills are committed with the code, so everyone working on the repo, and every agent, gets the same ones. Personal skills in `~/.claude/skills/` apply to all your projects instead. Install only what this project needs: each extra skill is one more description the agent has to weigh.

## Install for this template

| Skill | From | Why |
|---|---|---|
| `web-business-website` | `domains/web-developer/skills/` | The main method: pages, contact form, analytics, launch checklist |
| `web-frontend-engineering` | `domains/web-developer/skills/` | Next.js/React patterns, Core Web Vitals, WCAG 2.2 AA |

Add when needed:

| Skill | When |
|---|---|
| `web-landing-page` | The project shrinks to a single page |
| `web-cms-website` | The client wants to edit pages or run a blog themselves |
| `web-redesign` | You're replacing an existing site (URL map, 301s, SEO) |
| `web-ecommerce-store` | The site starts selling online |

## How to install

Copy each skill folder (with its `references/` and `scripts/`) into this folder:

```bash
SKILLS=/path/to/fruit-labs-skills/domains/web-developer/skills
cp -R "$SKILLS/web-business-website" .claude/skills/
cp -R "$SKILLS/web-frontend-engineering" .claude/skills/
```

Then check:

```bash
ls .claude/skills/*/SKILL.md     # one line per installed skill
```

Copies, not symlinks: a symlink points to a path on one machine and breaks for anyone else who clones the repo.

## Other agents

`AGENTS.md` at the project root is the shared rulebook for every agent. Codex, Cursor, Gemini and OpenCode don't read `.claude/skills/` on their own. Point them at a skill by name when it matters, for example: "follow `.claude/skills/web-business-website/SKILL.md`".

## Updating

Skills carry `metadata.version` and `last_verified` in their frontmatter. To update, compare versions, then copy the newer folder over the old one after reviewing the diff.
