---
name: skill-authoring
description: Writes, reviews and tests agent skills (SKILL.md folders) that trigger reliably and stay cheap on context. Covers the Agent Skills open standard, frontmatter limits, descriptions that trigger, progressive disclosure into references and scripts, evals with and without the skill, versioning, and syncing one hub copy into Claude Code, Codex, Cursor and other tools. Includes a linter for the Fruit Labs house contract. Use when the user says "write a skill", "turn this into a skill", "my skill never triggers", "review this SKILL.md", "lint skills", "skill description", or "share skills across tools".
license: MIT
metadata:
  author: Fruit Labs
  domain: agentic
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Skill authoring

You get a skill folder that an agent loads at the right moment, follows without guessing, and that costs as few tokens as possible: a sharp description, a short `SKILL.md`, depth in `references/`, deterministic work in tested `scripts/`, and evals that prove it beats no skill. The standard is the Agent Skills open specification (agentskills.io), Anthropic's skill authoring best practices, and this library's house contract (`docs/AUTHORING.md`), checked by `scripts/lint_skill.py`.

## Intake

Ask only what changes the result. Defaults apply when the user says "you decide".

1. **What job does the skill do, and what does "done" look like?** Default: derive it from the task the user just did by hand; name the deliverable.
2. **What do people actually type when they need it?** Default: collect 5 phrasings from the conversation and 5 likely synonyms.
3. **Which tools will load it?** Claude Code, claude.ai / API, Codex, Cursor, others. Default: portable, so only the six standard frontmatter fields (plus the house `metadata` block).
4. **Is any step fragile or repeated?** Default: yes for validation, conversion and file layout, so make those scripts; keep judgement calls as prose.
5. **Which house style?** Default: this library's contract (10 sections, ≤ 300 lines, `references/sources.md`). Outside the library: the open standard only.

## Output levels

- **quick:** frontmatter + a working `SKILL.md` draft, linted.
- **standard (default):** quick, plus `references/` split, `sources.md` with real URLs, 3+ example prompts, and a trigger eval set (10 should / 10 should-not).
- **detailed:** standard, plus tested scripts, a with/without-skill baseline on 3 real tasks, and a revised description from the trigger results.
- **expert:** detailed, plus multi-model checks (small and large model), a version/changelog policy, and hub-and-symlink distribution across tools.
- **Audience:** `beginner` explains the anatomy; `pro` gives the files and lint output; `client-ready` adds a one-page "what this skill does, how to install, how it was tested".

## Workflow

1. **Start from a real run, not imagination.** Do the task once without a skill (or read a transcript of it). Write down what the agent got wrong or had to be told: those gaps are the skill's content. Anthropic's guidance is "build evaluations first": 3 scenarios, a baseline without the skill, then minimal instructions that close the gaps.
2. **Name it.** kebab-case, 1–64 chars, `a-z0-9` and single hyphens, equal to the folder name, no `anthropic`/`claude`. Prefix generic names with the field (`web-seo-audit`, not `audit`). Check uniqueness: `grep -r '^name:' domains`.
3. **Write the description (the trigger).** It is the only text always in context, so it decides whether the skill is ever loaded. Third person. What it produces + when to use it + the phrasings users type, in quotes. Key use case first (Claude Code truncates description + `when_to_use` at 1,536 characters in the listing). House range 200–900 characters; the standard's hard cap is 1,024. Lean slightly "pushy": agents under-trigger more often than they over-trigger. Add "Do not use for …" when a neighbour skill competes.
4. **Write `SKILL.md` as an operating manual.** House order: Title + standard → Intake (3–7 questions with defaults) → Output levels → Workflow (numbered, exact commands) → Quality bar (checkable, mapped to real standards) → Common mistakes (failure / why / fix) → Verify before done → Handover → Examples (3+) → References. Only what the model does not already know; no tutorials on basics. Use one term per concept throughout.
5. **Disclose progressively.** Three levels: metadata (~100 tokens, always loaded) → `SKILL.md` body (loaded on trigger; keep it small: house limit 300 lines, standard advice < 500 lines and < 5,000 tokens) → `references/`, `scripts/`, `assets/` (read or run only when needed). Link every reference directly from `SKILL.md` (one level deep) and say *when* to read it. Reference files over 100 lines start with a contents list.
6. **Prefer scripts over inline code.** Deterministic steps (validate, convert, scan, lay out) become scripts the agent *runs*; only their output enters context. Scripts: standard library where possible, clear usage text, explicit errors, no magic numbers, read-only unless the job is to write, never delete without asking. Test each one: `python3 -m py_compile`, `bash -n`, and a dry run on sample data.
7. **Lint.** `python3 scripts/lint_skill.py <skill-dir>` (or `--all <repo-root>`, `--json`). Fix every ERROR; review WARNs. Sample output: `examples/lint-output.md`.
8. **Evaluate triggering.** Write `evals/trigger.json` like `examples/trigger-evals.json`: ~10 prompts that should load the skill (varied wording, indirect asks) and ~10 near-misses that should not. Run each in a fresh session; count hits and false hits. Tune the description, never the body, for trigger problems.
9. **Evaluate quality against a baseline.** Run 3 real tasks in fresh sessions with the skill on and off (Claude Code: `skillOverrides` set to `"off"`, or remove the folder). Grade both against the quality bar. Keep only content that changes the result; delete the rest.
10. **Version and ship.** Bump `metadata.version` (semver: patch = wording, minor = new section or script, major = changed behaviour or name) and `last_verified` when facts are re-checked. Distribute one hub copy and symlink it into each tool's skills folder rather than copying (`references/distribution.md`).

## Quality bar

- [ ] Frontmatter valid per agentskills.io: `name` 1–64 chars, kebab-case, equals folder; `description` ≤ 1,024 chars (house 200–900), no XML tags.
- [ ] House keys present: `license: MIT`, `metadata.author|domain|level|version|last_verified`.
- [ ] Description is third person and names deliverable, situations and real phrasings.
- [ ] `SKILL.md` ≤ 300 lines with the 10 sections in order; references one level deep.
- [ ] Every fact that can go stale is cited in `references/sources.md` with a URL; unverifiable items are marked.
- [ ] Scripts compile, have usage text, were run on sample data; destructive actions ask first.
- [ ] Trigger eval: ≥ 8/10 should-trigger hit, ≤ 1/10 should-not false hit.
- [ ] Baseline eval: the skill measurably beats no skill on ≥ 2 of 3 tasks.
- [ ] No personal data, client names, prices, secrets or home paths (`lint_skill.py` privacy warnings clean).
- [ ] `lint_skill.py` exits 0.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Skill never triggers | Description says what it *is*, not when to use it, or uses jargon users never type | Add "Use when…" with quoted user phrasings; re-run the trigger eval |
| Skill triggers on everything nearby | Description too broad, no boundary | Add "Do not use for …" naming the neighbour skill |
| Huge `SKILL.md` | Everything written inline "to be safe" | Move depth to `references/`, code to `scripts/`; keep the decision path in `SKILL.md` |
| Agent reads half a reference | Nested references or long files without a contents list | One level deep; contents list at the top of files > 100 lines |
| Uploading to the API fails | Tool-specific frontmatter (e.g. `argument-hint`) in a portable skill | Keep portable skills to the six standard fields + `metadata` |
| Facts rot silently | No dates, no sources | `last_verified`, URLs in `sources.md`, an "old patterns" section for deprecated ways |
| Copies drift between tools | The same skill pasted into five tool folders | One hub copy + symlinks; a doctor/fix step to repair broken links |
| Evals in the same session that wrote the skill | Leftover context hides gaps | Fresh session per eval run; compare with the skill off |
| Inline 80-line script re-typed every run | Script lives in prose | Ship it in `scripts/`, tell the agent to run it |

## Verify before done

Show the user:
1. `python3 scripts/lint_skill.py <skill-dir>` output with 0 errors.
2. `grep -r '^name:' <repo>/domains | sort | uniq -d` (or the tool's skill list) showing no duplicate name.
3. Script checks: `py_compile` / `bash -n` and one dry run output each.
4. Trigger eval table (prompt, expected, got) and the hit / false-hit counts.
5. At `detailed`+: the with/without baseline result per task.
If any is missing, say "not verified" and name it.

## Handover

- The skill folder: `SKILL.md`, `references/*.md` incl. `sources.md`, tested `scripts/`, `examples/`.
- Lint output and eval results (in `examples/` or the PR description).
- Install note: where the hub copy lives and which tool folders link to it.
- Changelog line with the new version.

## Examples

1. "Turn what we just did into a skill." → Gaps from the session become the workflow and mistakes, a scripted step for the fragile part, description with the user's own phrasings, lint clean, 3 example prompts.
2. "My deploy skill never fires." → Trigger eval with 20 prompts shows 3/10 hits; rewritten description with real phrasings and a "Do not use for" line reaches 9/10, 0 false hits.
3. "Review this SKILL.md before we publish." → Lint report, line count, section order, description rewrite, list of facts needing sources, privacy findings.
4. "Use the same skills in Claude Code, Codex and Cursor." → One hub folder, symlinks into each tool's skills path, a doctor check that every link resolves.

## References

- `references/spec.md`: the open standard's fields and limits, Claude Code extensions and what breaks portability, the house contract. Read when writing frontmatter or porting a skill.
- `references/evals.md`: trigger evals, baseline evals, grading, multi-model checks. Read at `standard`+.
- `references/distribution.md`: versioning, hub + symlinks across tools, the open-source skills manager pattern. Read when sharing skills.
- `references/sources.md`: all sources.
- `scripts/lint_skill.py`: validates a skill folder against the house contract; `--all`, `--json`; exit 1 on errors.
- `examples/lint-output.md`: sample lint runs (clean skills and a broken one).
- `examples/trigger-evals.json`: a trigger eval set to copy.
