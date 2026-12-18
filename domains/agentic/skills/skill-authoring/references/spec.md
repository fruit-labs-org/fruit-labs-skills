# Skill format: open standard, tool extensions, house contract

## Contents
- Agent Skills open standard (agentskills.io)
- Anthropic platform limits
- Claude Code extensions (not portable)
- Where tools load skills from
- Fruit Labs house contract (stricter)

## Agent Skills open standard

Folder: `skill-name/SKILL.md` (required) plus optional `scripts/`, `references/`, `assets/` and any other files.

| Field | Required | Constraint |
|---|---|---|
| `name` | yes | 1–64 chars; lowercase `a-z`, `0-9`, `-`; no leading/trailing hyphen; no `--`; must equal the parent folder name |
| `description` | yes | 1–1,024 chars; what it does and when to use it, with keywords |
| `license` | no | short licence name or bundled file name |
| `compatibility` | no | 1–500 chars; environment needs (product, packages, network). Most skills omit it |
| `metadata` | no | map of string keys to string values; use distinctive key names |
| `allowed-tools` | no | space-separated pre-approved tools, e.g. `Bash(git:*) Read` (experimental; support varies) |

Body: free Markdown. Progressive disclosure: metadata ~100 tokens at startup → body (< 5,000 tokens recommended, `SKILL.md` under 500 lines) on activation → resources on demand. File references are relative to the skill root and one level deep. Validator: `skills-ref validate ./my-skill` (reference library in the agentskills GitHub repo).

## Anthropic platform limits

- `name`: max 64 chars, no XML tags, must not contain the reserved words `anthropic` or `claude`.
- `description`: non-empty, max 1,024 chars, no XML tags, **third person** ("Processes Excel files…", not "I can help…").
- Naming advice: gerund (`processing-pdfs`) or noun phrase (`pdf-processing`); avoid vague (`helper`, `utils`).
- Body under 500 lines; reference files > 100 lines get a contents list; forward slashes in paths; refer to MCP tools by fully qualified name.
- claude.ai and the API accept only the six standard fields: an extra key such as `argument-hint` fails upload with "Unexpected key(s) in SKILL.md frontmatter".

## Claude Code extensions (not portable)

`when_to_use` (appended to the description; combined text truncated at 1,536 chars in the listing), `argument-hint`, `arguments`, `disable-model-invocation` (only the user can invoke), `user-invocable: false` (hidden from `/`), `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context: fork` (+ `agent`, `background`), `hooks`, `paths`, `shell`. Unknown fields are ignored in Claude Code but break uploads elsewhere, so keep them out of portable skills.

Testing in Claude Code: `/skill-name` for direct invocation (`/reload-skills` if missing); ask a matching question to test auto-loading; compare with the skill off via `{"skillOverrides": {"my-skill": "off"}}`.

## Where tools load skills from

- Claude Code: personal `~/.claude/skills/<name>/SKILL.md`; project `.claude/skills/<name>/SKILL.md` (commit to share); nested `<subdir>/.claude/skills/`; plugin `<plugin>/skills/<name>/` (invoked as `/plugin:name`); enterprise via managed settings.
- Other tools (Codex, Cursor, Gemini CLI, OpenCode and others) read SKILL.md folders from their own skills directories; paths differ by tool and release, so check each tool's docs or let a skills manager resolve them.

## Fruit Labs house contract (stricter than the standard)

From `docs/AUTHORING.md` in this repository:
- Frontmatter keys exactly: `name`, `description` (200–900 chars, third person, trigger words), `license: MIT`, `metadata` with `author: Fruit Labs`, `domain`, `level: proven|starter`, `version`, `last_verified`.
- `name` unique across the whole repo and equal to the folder; prefix generic names.
- `SKILL.md` ≤ 300 lines, sections in order: Title paragraph, Intake, Output levels, Workflow, Quality bar, Common mistakes, Verify before done, Handover, Examples, References.
- `references/sources.md` always, with URLs. Scripts optional and only if tested.
- No personal data, client names, prices or secrets; placeholders such as `<brand>`, `gpu-box`, `/path/to/project`.
`scripts/lint_skill.py` checks all mechanical parts of this list; content quality still needs a human or model review.
