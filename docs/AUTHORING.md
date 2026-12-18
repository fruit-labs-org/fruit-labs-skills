# Authoring contract: every skill follows this

Fruit Labs Skills is a library of expert skills for AI agents. It's grouped by profession, and it comes from real client work plus deep research. Every agent writing skills must follow this file exactly.

## Layout
```
domains/<domain>/
  README.md              # domain overview + list of skills (name, one line, level)
  CHEATSHEET.md          # one printable page: the 15–25 most important rules/commands of the domain
  skills/<skill-name>/
    SKILL.md             # required, <= 300 lines
    references/*.md      # deep detail, loaded only when needed; always include sources.md
    scripts/*            # optional, tested, safe helpers
    examples/*           # optional sample inputs/outputs
```
- `<skill-name>` is kebab-case, **unique across the whole repo**, and equal to the frontmatter `name`. Prefix it when the name is generic, for example `web-seo-audit` rather than `audit`.
- The language is English only.

## Frontmatter (exact keys)
```yaml
---
name: skill-name
description: <what it does + when to use it, with the trigger words people actually type; 200-900 chars; third person>
license: MIT
metadata:
  author: Fruit Labs
  domain: <domain>
  level: proven | starter     # proven = method used on real paid work; starter = researched, not yet proven on a job
  version: 1.0.0
  last_verified: 2026-12-18
---
```
The description decides whether the AI ever loads the skill. Name the deliverable, the situations and the common phrasings. Example: "Use when the user asks for a logo, brand mark, or 'make me a logo'".

## SKILL.md sections (in this order)
1. `# Title`, then one paragraph: what you get, and the standard the result meets.
2. `## Intake`: only the questions that change the result. List 3–7 questions, each with a **recommended default** so the agent can proceed when the user says "you decide". If the brief already answers a question, don't ask it.
3. `## Output levels`: what `quick`, `standard`, `detailed` and `expert` each produce for this skill, and the audience switch (`beginner`, `pro`, `client-ready`). The default is `standard`.
4. `## Workflow`: numbered steps with exact commands, file names and tool settings. Prefer running a script over writing long code inline.
5. `## Quality bar`: a checklist mapped to real standards. Examples: WCAG 2.2 AA, OWASP ASVS, Core Web Vitals, Apple HIG, Material 3, Play/App Store review rules, IPC-2221, print bleed/CMYK, loudness (−14 LUFS for YouTube), GST/SST invoice fields. Each item is checkable (yes/no).
6. `## Common mistakes`: the failure, why it happens, and the fix. Use real-world experience, not platitudes.
7. `## Verify before done`: the self-test the agent must run and show. Examples: run the tests, render and look at frames, validate the export, Lighthouse score, proofread against the intake answers. Nothing is "done" without proof.
8. `## Handover`: the files and notes delivered to the client or user.
9. `## Examples`: 3+ copy-ready user prompts, each with a short description of the expected result.
10. `## References`: links to the files in `references/` and when to read each.

## Depth bar ("senior expert", research-level)
- **Research first.** Use web search to check current (2026) versions, official docs and standards. Cite them in `references/sources.md` with URLs. Don't invent facts, numbers, APIs or flags. If something can't be verified, leave it out or mark it.
- **Write like a practitioner with decades of experience:**
  - decision guides ("use X when…, Y when…")
  - real trade-offs and numbers (sizes, timings, limits)
  - the pitfalls juniors hit
- **Save tokens:**
  - put the essentials in SKILL.md and the depth in references
  - use templates and checklists instead of prose
  - no filler
- **Make every skill end-to-end usable by an AI with only standard tools:** shell, files, web, and optionally MCP connectors.

## Safety and privacy (hard rules)
- **No personal data:** no names of people or clients, no emails, phone numbers, IPs, usernames or home paths. Use placeholders such as `<brand>`, `gpu-box` and `/path/to/project`.
- **No prices or rates. No secrets.** Use env var names only, such as `STRIPE_SECRET_KEY`.
- **Scripts must be safe:**
  - no downloads from untrusted sources
  - ask before deleting or overwriting anything
  - no `rm -rf` on computed paths without checks
  - no `curl | sh`
- **Legal, medical and finance content** gives structure and checklists, and tells the user to get professional review. It never gives personal advice.
- **Never weaken security**, and never bypass CAPTCHAs, store review or platform rules.

## Domain files
- **`README.md`:** the domain in two lines, then a bulleted list `- **skill-name** (proven|starter): one line`.
- **`CHEATSHEET.md`:** one page (under 120 lines). Headings plus tight bullets, printable.
