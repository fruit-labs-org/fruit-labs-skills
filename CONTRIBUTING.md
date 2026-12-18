# Contributing

Thanks for helping make AI agents better at real work.

## Add or improve a skill
1. Read [`docs/AUTHORING.md`](docs/AUTHORING.md). Every skill follows the same format and sections.
2. Put new skills at `domains/<domain>/skills/<skill-name>/SKILL.md`. The name must be unique across the repo.
3. Cite your sources in `references/sources.md`. Don't invent facts, versions or flags.
4. Ship scripts only if you have tested them, and keep them safe (no `curl | sh`, no unchecked deletes).
5. Run the checks:
   ```
   node scripts/validate.mjs --strict
   node scripts/gen-marketplace.mjs
   claude plugin validate .        # if you have Claude Code
   ```
6. Open a pull request. Explain what real situation the skill handles and how you tested it.

## Levels
- `starter`: researched and complete, not yet used on a real job.
- `proven`: used on real work, with measured results folded in. Open a PR with the evidence (anonymised) to promote a skill.

## Rules
- English only.
- No personal data, client names, prices or secrets.
- Respect third-party licences. Keep their `NOTICE.md` and licence text.

## Report a problem
Use the "Did this work?" link on any skill page, or open an issue with the skill name, your agent and what happened.
