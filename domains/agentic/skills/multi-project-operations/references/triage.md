# Triage playbook

## Daily pass (about 10 minutes)
1. Run `python3 scripts/portfolio_status.py /path/to/projects`.
2. **BLOCKED:** for each blocker, write one line: the question, the options, and your default.
   ```
   docs-site: keep /v1 docs online or archive them? Default: archive behind a banner link. Reply "keep" to keep.
   ```
   Send all of them in one message. Don't drip-feed questions.
3. **ACTIVE rows older than 2 days:** the session likely died. Resume it (checklist below) or reset it to READY with a fresh Next step.
4. Pick the next 3 projects. Usually that's the blocked ones the user just unblocked, then deadline work, then READY rows with the oldest update.

## Weekly pass (about 30 minutes)
- Run the full board plus CSV. Compare it with last week: what moved, what didn't.
- **STALE** (older than the threshold): decide for each and log it in that repo's MEMORY.md:
  - **archive:** state is final. Write "Archived YYYY-MM-DD because…" and remove it from scanning (move it to an `archive/` folder, after asking).
  - **revive:** set a concrete Next step and an owner.
  - **pause:** write "Paused until <event/date>". Set the blocker to that event so it shows as BLOCKED, not STALE.
- Rewrite any MEMORY.md over 150 lines.
- Spot-check 3 random repos with `memory_lint.py`.

## Cold-resume checklist (one repo)
1. Read `AGENTS.md`, then `MEMORY.md`.
2. Run `git status --short` and `git log --oneline -5`. Do they match "In progress"?
   - If there are uncommitted changes MEMORY.md doesn't describe, read the diff, then add a line to In progress before changing anything.
   - If a branch or worktree is in use, run `git worktree list` and check you're in the right one.
3. Run the test or build command from AGENTS.md to get a baseline. Note failures that existed before you touched anything.
4. Do Next steps item 1. Update MEMORY.md as soon as it's done.

## WIP rules that held up
- 2–3 ACTIVE projects per agent session. More means shallow progress everywhere.
- One heavy job (render, big build, model run) per machine at a time. Queue the rest.
- The user's review time is the real bottleneck. Batch review requests, the same way you batch questions.

## Status meanings (as computed by the script)
| Status | Rule | Typical action |
|---|---|---|
| BLOCKED | Open questions / blockers has at least one real item ("None" is ignored) | Ask the user, or unblock it yourself |
| NO-DATE | No `_Last updated: YYYY-MM-DD` line | Rewrite MEMORY.md from git history |
| STALE | Age > `--stale-days` | Archive, revive or pause |
| NO-NEXT | Next steps is empty | Set a concrete next action |
| ACTIVE | Unchecked `- [ ]` items in In progress | Confirm an owner, or resume |
| READY | Has a next step, nothing in flight | Available to start |
