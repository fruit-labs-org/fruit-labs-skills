# Next.js business site: project template

A starting folder for a small business website (up to 5 pages, contact form, analytics) built with Next.js. It holds the agent files, not the app: any agent (Claude Code, Codex, Cursor, Gemini, OpenCode) can pick it up and continue where the last one stopped.

## What's inside

| File | Purpose |
|---|---|
| `AGENTS.md` | Permanent project facts: stack, commands, layout, conventions, deploy rules. Fill in the `<placeholders>`. |
| `MEMORY.md` | Where the work stands: goal, in progress, next steps, decisions. Update it after every meaningful step. |
| `CLAUDE.md` | One line, `@AGENTS.md`, so Claude Code loads the same rules. |
| `.claude/skills/README.md` | Which Fruit Labs skills to install in this project and how. |

## Start a project

1. Copy this folder and rename it: `cp -R templates/nextjs-business-site /path/to/<project>`.
2. Scaffold the app inside it. `create-next-app` refuses a folder that has files it might overwrite, so scaffold into a temporary folder and move the files in:
   ```bash
   cd /path/to/<project>
   npx create-next-app@latest app-tmp --typescript --tailwind --eslint --app --src-dir --use-npm
   # review, then move everything (including dotfiles) from app-tmp/ to the project root, and remove the empty app-tmp/
   ```
   Don't overwrite this template's `AGENTS.md`, `CLAUDE.md` or `README.md`. If the scaffold generated its own versions, merge anything useful into these and discard the copies.
3. Install the skills listed in `.claude/skills/README.md`.
4. Fill in every `<placeholder>` in `AGENTS.md` and set the goal in `MEMORY.md`.
5. `git init`, then commit `AGENTS.md`, `MEMORY.md`, `CLAUDE.md` and `.claude/skills/` with the code.

No `node_modules` ships with the template. Run `npm install` after scaffolding.

## Working rules (short version, full list in `AGENTS.md`)

- Mobile-first. Check every page at 360 px wide before desktop.
- Show UI changes on `http://localhost:3000` and get approval before deploying.
- Every domain gets SSL. Loading states use one spinner component.
- After a deploy, report it as a bulleted list: what, where, version, what's left.
