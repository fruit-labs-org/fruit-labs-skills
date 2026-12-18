# Sample lint_skill.py runs

Real output from `scripts/lint_skill.py` (2026-12-18).

## 1. Clean skills (exit 0)

```text
$ python3 scripts/lint_skill.py domains/devops-and-qa/skills/debugging-root-cause domains/agentic/skills/mcp-integration domains/agentic/skills/safe-agent-operations
OK   debugging-root-cause
OK   mcp-integration
OK   safe-agent-operations

3 skill(s), 0 error(s), 0 warning(s)
exit=0
```

## 2. A deliberately broken skill (exit 1)

The sample folder `Bad_Skill/` has a folder/name mismatch, a 22-character first-person description, a wrong licence, incomplete metadata, sections missing and out of order, a missing `references/sources.md` and links to files that do not exist.

```markdown
---
name: bad-skill
description: I can help with stuff.
license: Apache-2.0
metadata:
  author: Someone
  level: expert
  version: 1.0
---

# Bad skill

## Workflow
Run scripts/missing.sh then read references/nope.md.

## Intake
- what?

## Examples
1. "do it"
```

```text
$ python3 scripts/lint_skill.py Bad_Skill
FAIL Bad_Skill
  ERROR  metadata key missing: domain
  ERROR  metadata key missing: last_verified
  ERROR  name 'bad-skill' != folder 'Bad_Skill'
  ERROR  description is 22 chars (must be 200-900)
  ERROR  metadata.level must be proven|starter, got 'expert'
  ERROR  metadata.version must be x.y.z, got '1.0'
  ERROR  section missing: '## Output levels'
  ERROR  section out of order: '## Workflow'
  ERROR  section missing: '## Quality bar'
  ERROR  section missing: '## Common mistakes'
  ERROR  section missing: '## Verify before done'
  ERROR  section missing: '## Handover'
  ERROR  section missing: '## References'
  ERROR  references/sources.md not found
  ERROR  SKILL.md names 'references/nope.md' but it does not exist
  WARN   description should be third person ('Builds...', 'Use when...')
  WARN   description has no 'Use when ...' trigger clause
  WARN   license is 'Apache-2.0' (house style is MIT)
  WARN   Examples has 1 list items (want >= 3)
  WARN   SKILL.md names 'scripts/missing.sh' but it is not in the skill (fine if it means a project file)

1 skill(s), 15 error(s), 5 warning(s)
exit=1
```

## 3. JSON mode for agents (trimmed)

```json
{
  "skills": [
    {
      "skill": "Bad_Skill",
      "path": "/path/to/Bad_Skill",
      "errors": [
        "metadata key missing: domain",
        "metadata key missing: last_verified",
        "name 'bad-skill' != folder 'Bad_Skill'",
        "..."
      ],
      "warnings": [
        "description should be third person ('Builds...', 'Use when...')",
        "..."
      ]
    }
  ],
  "error_count": 15,
  "warning_count": 5
}
```

Gate CI or an agent on `error_count == 0` (or the exit code). Warnings are for review, not blockers.
