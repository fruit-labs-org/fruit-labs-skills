---
title: Writing your own skill
description: Turn a method you trust into a skill any agent can follow.
---

# Writing your own skill

The quickest path is to ask your agent to do it with a skill-writing skill: {{skill-authoring}}

Every skill in this library follows the same contract, [AUTHORING.md](https://github.com/fruit-labs-org/fruit-labs-skills/blob/main/docs/AUTHORING.md). Use it for your own skills too.

## The shape

```
my-skill/
  SKILL.md          # required, <= 300 lines
  references/*.md   # depth, loaded only when needed; include sources.md
  scripts/*         # optional, tested helpers
  examples/*        # optional sample inputs and outputs
```

```yaml
---
name: my-skill
description: What it does and when to use it, with the phrases people actually type.
license: MIT
metadata:
  author: <you>
  level: proven | starter
  version: 1.0.0
  last_verified: 2026-12-18
---
```

## Sections, in order

1. Title and one paragraph: what you get and the standard it meets.
2. **Intake**: 3–7 questions, each with a recommended default.
3. **Output levels**: `quick`, `standard`, `detailed`, `expert`, plus the audience switch.
4. **Workflow**: numbered steps with exact commands and settings.
5. **Quality bar**: yes/no checks mapped to real standards.
6. **Common mistakes**: the failure, why it happens, the fix.
7. **Verify before done**: the self-test the agent must run and show.
8. **Handover**: what gets delivered.
9. **Examples**: 3+ copy-ready prompts.
10. **References**: which file to read, and when.

## Tips

- **The description decides everything.** If it doesn't name the deliverable and the words people type, the skill never loads.
- **Write from real jobs.** Note what actually went wrong last time; that's the "Common mistakes" section.
- **Test the scripts** (`bash -n`, `python3 -m py_compile`, a dry run) before you ship them.
- **No personal data, prices or secrets.** Use placeholders and env var names.

Want to contribute? Open a pull request on [GitHub](https://github.com/fruit-labs-org/fruit-labs-skills).
