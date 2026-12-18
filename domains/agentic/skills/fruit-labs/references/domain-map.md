# Domain map

Every folder under `domains/`. Skill names change as the library grows: confirm with
`scripts/skill_catalog.py` or the domain's `README.md` before routing to a name.

## Domains

| Folder | Covers | Typical deliverables |
|---|---|---|
| `web-developer` | Websites and web apps | Landing page, business site, custom web app, e-commerce front end |
| `mobile-developer` | iOS/Android/cross-platform apps | App builds, store-ready binaries |
| `desktop-developer` | macOS/Windows/Linux apps | Signed, notarized installers |
| `software-solutions` | Plugins, integrations, custom business software | WordPress plugin, internal tools |
| `game-developer` | Browser and mobile games | HTML5 game, store/portal packages |
| `devops-and-qa` | Hosting, CI/CD, debugging, reliability | Deploy pipeline, root-cause fix |
| `video-editor` | Edits, cuts, captions, delivery | Reels, YouTube edits, subtitles |
| `motion-and-audio` | Motion graphics, music, SFX, voiceover | Titles, animated explainers, audio mix |
| `social-media-manager` | Calendars, captions, posting | Monthly content pack, captions, hashtags |
| `graphic-designer` | Logos, print, social graphics | Logo set, brand kit, posters |
| `ui-ux-designer` | Interfaces, flows, design systems | Wireframes, prototypes, tokens |
| `3d-artist` | 3D models, scenes, product films | Rendered stills, 4K product film |
| `circuit-designer` | Electronics, PCBs | Schematic, PCB layout, BOM |
| `data-and-cms` | Databases, CMS, content models | Schema, CMS setup, migrations |
| `ai-and-automation` | AI features, workflow automation | Chatbot, automations, RAG app |
| `seo-and-content` | Search and written content | SEO audit, blog posts, metadata |
| `business-documents` | Proposals, invoices, contracts, decks | Proposal, quote, SOW (with professional review) |
| `business-analyst` | Requirements, process, market analysis | BRD, user stories, process maps |
| `tester-qa` | Test plans and testing | Test plan, test cases, bug reports |
| `teacher` | Lessons, explanations, assessment, study plans | Lesson plan, quiz with key, rubric, flashcards |
| `trainer` | Consulting and training services | Consultation summary, project plan, course, workshop |
| `support-and-ops` | Domains, email, maintenance, stores, workstations, cleanup | DNS/email setup, retainer, store listing, safe cleanup |
| `agentic` | Running AI agents at scale | Plans, contracts, orchestration, memory, safety, skills |
| `voice-ai-elevenlabs` | Third-party ElevenLabs skills: speech, agents, dubbing, music, SFX | Voiceover, voice agent, transcript, dubbed video |

Other folders may exist (for example vendor skill packs such as a voice-AI domain). Include
them when the catalogue shows them.

## Request → domain decision table

| The request says… | Route to |
|---|---|
| "website", "landing page", "online store front end" | `web-developer` |
| "domain", "DNS", "SSL", "business email", "emails go to spam" | `support-and-ops` (domain/DNS/email skill) |
| "app", "iOS", "Android", "Flutter", "React Native" | `mobile-developer` |
| "publish to App Store / Play Store", "rejected by review" | `support-and-ops` (store publishing) + `mobile-developer` |
| "Mac app", "Windows app", "installer", "notarize" | `desktop-developer` |
| "plugin", "integration", "internal tool" | `software-solutions` |
| "game" | `game-developer` |
| "deploy", "server", "CI", "it's broken", "bug" | `devops-and-qa` |
| "edit this video", "reel", "subtitles" | `video-editor` |
| "animation", "titles", "music", "voiceover", "sound effects" | `motion-and-audio` |
| "posts", "content calendar", "captions", "hashtags" | `social-media-manager` |
| "logo", "poster", "flyer", "brand kit" | `graphic-designer` |
| "UI", "UX", "wireframe", "prototype", "design system" | `ui-ux-designer` |
| "3D", "Blender", "render", "product film" | `3d-artist` |
| "PCB", "schematic", "circuit" | `circuit-designer` |
| "database", "CMS", "content model", "import data" | `data-and-cms` |
| "chatbot", "automate", "AI feature", "agent for my business" | `ai-and-automation` |
| "SEO", "rank", "blog", "copy" | `seo-and-content` |
| "proposal", "quotation", "invoice", "contract", "pitch deck" | `business-documents` |
| "requirements", "process", "feasibility", "market" | `business-analyst` |
| "test plan", "test cases", "QA" | `tester-qa` |
| "lesson", "explain", "quiz", "exam", "rubric", "flashcards", "study plan" | `teacher` |
| "consultation", "project plan", "train me", "course", "workshop" | `trainer` |
| "maintenance", "retainer", "second machine", "GPU box", "clean up disk" | `support-and-ops` |
| "plan this for agents", "run in parallel", "many projects", "variants", "MCP", "write a skill", "is this safe" | `agentic` |

Ties: prefer the domain that owns the **deliverable**, then add supporting domains as chain steps.
Learning requests ("teach me X") go to `teacher` or `trainer` first, with the X domain as content source.

## Agentic skills (this domain)

- `fruit-labs`: this router.
- `agentic-planner`: brief → tasks → contract files.
- `multi-agent-orchestration`: shared spec, parallel narrow agents, review gates.
- `multi-project-operations`: many repos, AGENTS.md/MEMORY.md, portfolio board.
- `batch-design-variants`: one brief → variants → contact sheet → pick.
- `multi-machine-compute`: spread work across a laptop and a GPU box.
- `mcp-integration`: connect tools via MCP with least privilege.
- `agent-memory-handover`: project memory so any agent resumes cold.
- `safe-agent-operations`: confirmations, secrets, backups, injection awareness.
- `skill-authoring`: write and test skills for this library.
