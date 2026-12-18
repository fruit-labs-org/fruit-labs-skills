# Versioning and distributing skills across tools

## Versioning

- `metadata.version` is semver: patch = wording or fixes; minor = new section, reference or script; major = renamed skill, changed behaviour or removed capability.
- `metadata.last_verified` = the date facts were last checked against sources, not the date of any edit.
- Keep deprecated ways in an "Old patterns" note in a reference file instead of deleting them silently, so agents meeting old setups still recognise them.
- Renaming breaks triggers and links: keep the old name as a thin skill pointing to the new one for one release, or note it in the changelog.

## One hub copy, many tools

Problem: the same skill copied into five tools' folders drifts within a week.

Pattern:
1. Keep exactly one copy of each skill in a **hub** folder (a git repo is ideal).
2. **Symlink** each skill folder from the hub into every tool's skills directory (Claude Code `~/.claude/skills/<name>`, and the equivalent folders of Codex, Cursor, Gemini CLI, OpenCode and others).
3. Enable or disable per tool by adding or removing the link, never by editing copies.
4. Run a **doctor** check: every link resolves, no unmanaged copies shadow a hub skill, no duplicate names. Fix by re-linking.
5. Agents should script this with JSON output and non-interactive flags, and gate on the reported issue count rather than only the exit code.

Ready-made: the open-source Skills Manager (desktop app + `skm` CLI) implements this pattern with `skm init`, `skm adopt` (move unmanaged skills into the hub), `skm list`, `skm enable`/`disable` per tool, `skm doctor` and `skm fix`, each with `--json`. Source: https://github.com/jiweiyeah/skills-manager

Caveats:
- Some tools or sandboxes do not follow symlinks; check each tool once after linking (`/skill-name` or the tool's skill list).
- Cloud sessions (claude.ai, the API) do not see local folders; upload a zip or use a plugin/marketplace there.
- A project-level `.claude/skills/` copy is right when the skill belongs to one repo and should be reviewed with its code.

## Packaging for others

- Library or marketplace: a repo with one folder per skill, a README listing name, one line and level, and a release zip per domain.
- Claude Code plugin: skills under `<plugin>/skills/`, invoked as `/plugin:skill`.
- Always ship `references/sources.md` and the licence; never ship secrets, personal data or absolute paths.
