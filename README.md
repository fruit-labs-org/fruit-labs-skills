# Fruit Labs Skills

**Senior-expert skills for every field, for any AI agent.** They were learned from real-time work across web, mobile, games, 3D, video, design, data, AI, business, teaching and more.

Load a skill and a general AI works like a seasoned specialist:
- it asks the right questions
- it follows a proven method
- it checks its work against real standards
- it proves the result before calling it done

Browse, search and install at **https://skills.fruitlabs.online**.

## Why it makes your AI better
- **Clear requirements first.** Every skill starts with a short intake: only the questions that change the result, each with a recommended default.
- **Four output levels:** `quick`, `standard`, `detailed` and `expert`, for a `beginner`, `pro` or `client-ready` audience.
- **Saves tokens.** The AI sees one line per skill until it needs one. Deep material sits in `references/` and is read only on demand, and scripts do the heavy lifting.
- **Testing built in.** Every skill ends with a "verify before done" step.
- **Research-backed.** Each skill cites official docs and standards (WCAG 2.2, OWASP, Core Web Vitals, platform store rules, IPC and more) in `references/sources.md`.
- **Badges:** `proven` (used on real paid work), `starter` (researched, not yet proven on a job), and `third-party` (bundled from another author under its licence).

## Install

### The easy way: paste a prompt
Open **https://skills.fruitlabs.online/install** and:
1. Pick **all** skills, whole **domains**, or **single skills**.
2. Pick your agent (Claude Code, Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot or other) and the scope: **global** (every project) or **project** (this repo only).
3. Copy the generated prompt into your agent. It downloads the skills from this repo, shows you the file list, asks before writing, and installs them in the right folder.

### Claude Code plugin marketplace
```
/plugin marketplace add fruit-labs-org/fruit-labs-skills
/plugin install all@fruit-labs-skills          # everything
/plugin install 3d-artist@fruit-labs-skills    # or one domain
```

### By hand
Download a domain zip from the [latest release](https://github.com/fruit-labs-org/fruit-labs-skills/releases/latest), or clone the repo. Copy the skill folders (`domains/<domain>/skills/<skill>`) into your agent's skills folder:
- Claude Code: `~/.claude/skills/` (global) or `.claude/skills/` (project)
- Other agents: see the install page for each agent's folder.

### Without installing
Every skill is plain Markdown at `https://skills.fruitlabs.online/raw/<domain>/<skill>/SKILL.md`. Any AI that can read a link can follow it. There is also [`llms.txt`](https://skills.fruitlabs.online/llms.txt) and [`skills.json`](https://skills.fruitlabs.online/skills.json).

## Domains
| Domain | What it covers |
|---|---|
| web-developer | landing pages, business and CMS sites, e-commerce, web apps, frontend, backend |
| mobile-developer | Android, iOS, cross-platform, store publishing |
| desktop-developer | Windows, macOS, Linux, cross-platform desktop |
| software-solutions | WordPress plugins, Chrome extensions, bots, course platforms, billing/POS, IoT firmware |
| game-developer | web, 2D mobile, desktop and 3D games, game design |
| devops-and-qa | speed and security, hosting and deploy, debugging, CI/CD, monitoring |
| video-editor | edits, reels and shorts, finishing and mastering, Premiere Pro via MCP |
| motion-and-audio | explainers, logo intros, thumbnails, podcasts, voiceover, subtitles, film music and SFX |
| social-media-manager | content plans, captions, analytics, ads, posting workflows |
| graphic-designer | logos, print, banners, posters, brand kits, packaging, photo editing, e-books |
| ui-ux-designer | research and flows, prototypes, design systems, landing pages, UX audits |
| 3d-artist | product models, product films, animation, lighting, physics, render farm, AI upscale, 3D print, web AR |
| circuit-designer | schematics and BOM, PCB layout, full circuit design |
| data-and-cms | migration, CMS setup, data cleanup, dashboards, spreadsheet automation |
| ai-and-automation | chatbots, workflow automation, business tools, payments, LLM apps, AI workshops |
| seo-and-content | SEO audits, monthly SEO, copywriting, blogs, newsletters, translation, AI-search visibility |
| business-documents | market research, pitch decks, business plans, CVs, quotations, professional messages |
| business-analyst | requirements, user stories, BRD/SRS/PRD, process maps, estimation, risk |
| tester-qa | test plans, automation, accessibility, performance, security, release checklists |
| teacher | lesson plans, explanations at any level, quizzes, rubrics, study plans |
| trainer | consultations, planning sessions, 1-to-1 training, courses, workshops |
| support-and-ops | domains and email, maintenance, store publishing, workstations, storage |
| agentic | planning, multi-agent orchestration, 100-project operations, MCP, memory, safety, writing skills |
| voice-ai-elevenlabs | official ElevenLabs voice, speech, music and SFX skills (third-party, MIT) |

Start with the **`fruit-labs`** router skill in `agentic`. It reads any request and picks and chains the right skills.

## Project templates
`templates/` holds ready project folders with `AGENTS.md`, `MEMORY.md` and a list of the skills to install at project level. There's a Blender film project and a Next.js business site.

## Contributing
New skills and fixes are welcome. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/AUTHORING.md`](docs/AUTHORING.md). Run `node scripts/validate.mjs` before opening a pull request.

## License
MIT © Fruit Labs. Skills in `domains/voice-ai-elevenlabs` are © 2024 ElevenLabs under MIT (see its `NOTICE.md`).

Made by [Fruit Labs](https://fruitlabs.online) · [Founder portfolio](https://www.vishwanath.space)
