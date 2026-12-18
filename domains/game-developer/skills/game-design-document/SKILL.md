---
name: game-design-document
description: Writes a game design document (GDD) for an original game, from a one-page pitch to a living GDD, and runs structured playtests that turn player behaviour into design changes. Covers pillars, core loop, mechanics, progression, economy and sinks/faucets, level design beats, scope and milestones, originality check, playtest protocols (think-aloud, observation, surveys, metrics), and separating bugs from design feedback. Use when the user asks for a GDD, game design doc, game concept, one-pager, pitch doc, core loop, game economy, level design plan, playtest plan, playtest survey, or "is my game fun".
license: MIT
metadata:
  author: Fruit Labs
  domain: game-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Game design document and playtesting

You get a GDD that a small team can build from without guessing: a one-page summary anyone can read in two minutes, then a living document with pillars, a core loop diagram, every mechanic with tunable numbers, a progression and economy model, level beats, scope and milestones. Paired with it, a repeatable playtest kit (script, observation sheet, survey, metrics) and a summary that turns findings into ranked changes. The bar: every feature traces to a pillar, every number lives in one tuning table, and every design claim ("it's fun", "it's too hard") has playtest evidence.

**Original IP only.** Never clone an existing game, its name, characters, story, art direction, audio, UI or level layouts. Genre conventions and mechanics in common use are fine; copying a specific game's expression is not. The GDD includes an originality check section.

## Intake

1. **Elevator pitch in one sentence?** Default: draft three options from the user's idea and let them pick.
2. **Platform and session length?** Default: PC + mobile, 10–20 minute sessions.
3. **Team size and time budget?** Default: 1–3 people, 3–6 months to v1.0; scope accordingly.
4. **Business model?** Default: premium (no economy pressure). Free-to-play adds an economy and monetisation chapter.
5. **Target players and reference feelings** (not "clone X": describe the feeling, e.g. "tense, short, mastery-driven")? Default: derived from the pitch.
6. **Stage?** Default: pre-production (concept → prototype). Playtest kit is tuned to stage: paper/greybox, vertical slice, or beta.

## Output levels

- **quick**: one-page GDD (pitch, pillars, core loop, target player, platforms, scope, unique hook).
- **standard** (default): one-pager + living GDD (`docs/gdd/` folder of short pages) + tuning table + one playtest kit.
- **detailed**: standard + economy model spreadsheet (faucets/sinks per hour), level beat charts for each level, milestone plan, risk register.
- **expert**: detailed + analytics event spec mapped to design questions, multi-round playtest plan with success thresholds, accessibility plan against Game Accessibility Guidelines.
- **Audience**: `beginner` explains terms (loop, pillar, faucet); `pro` is terse tables; `client-ready` adds a pitch-deck-ready one-pager and visuals list.

## Workflow

1. **One-pager** from `references/gdd-template.md` (section 1). Max one page. Get user approval before writing more.
2. **Pillars**: 3 short statements that decide arguments ("Every run lasts under 10 minutes"). Each later feature must cite a pillar or be cut.
3. **Core loop**: draw it (Mermaid `flowchart` in markdown): action → feedback → reward → choice → action. Add the meta loop (session → progression) and, if relevant, the long-term loop.
4. **Mechanics pages**: one page per mechanic: purpose (which pillar), rules, inputs, feedback (visual/audio/haptic), tunable values (in `docs/gdd/tuning.csv`, never scattered in prose), edge cases, accessibility options.
5. **Progression and difficulty**: difficulty curve per level/time; new mechanic introduced safely → tested → combined → mastered.
6. **Economy** (if any currencies): list faucets and sinks with rates per hour of play; target inflation/deflation; check no dominant strategy. For paid randomised items, odds disclosure is mandatory on both mobile stores — see `mobile-2d-game`.
7. **Level design**: beat chart per level (intro, teach, test, twist, climax, rest), critical path, optional paths, landmarks; greybox before art.
8. **Originality check** (GDD section): list reference games honestly, then what is different in mechanics, setting, characters, art direction and names; search the planned title in stores and trademark databases (e.g. the relevant national office or WIPO Global Brand Database) and record results; flag any lookalike risk for legal review.
9. **Scope and milestones**: feature list tagged must/should/could; milestones (prototype, vertical slice, alpha, beta, release) with exit criteria.
10. **Playtest** with `references/playtesting.md`: write goals as questions ("Do players discover the dash within 2 minutes without a prompt?"), choose method, run 5–8 players per round for qualitative issues, log observations, survey, collect metrics.
11. **Analyse**: tag every note as `bug`, `usability`, `design`, or `opinion`; count how many players hit each; rank by severity × frequency. Use `python3 scripts/playtest_summary.py notes.csv` to tally.
12. **Update the GDD**: change log entry per decision ("Dash cooldown 1.2 s → 0.8 s because 5/7 players felt sluggish"). The GDD is living; date every change.

## Quality bar

- [ ] One-pager fits on one page and states pitch, pillars, core loop, audience, platforms, hook, scope.
- [ ] Every feature cites a pillar; features without one are cut or moved to "could".
- [ ] All tunable numbers live in one tuning table with units and owner.
- [ ] Core loop diagram exists and matches the prototype.
- [ ] Economy (if any) lists faucets/sinks with per-hour rates and has been simulated or spreadsheet-checked.
- [ ] Originality check completed: differences listed, title searched, no copied names/characters/art/levels.
- [ ] Accessibility section covers Game Accessibility Guidelines basic tier (remapping, subtitles, separate volumes, no colour-only info, difficulty options, readable default text size).
- [ ] Playtest plan has written questions, a script, consent/recording note, 5+ participants per round who are not the team.
- [ ] Findings are tagged bug/usability/design/opinion, counted, ranked, and each has an owner and decision.
- [ ] Change log dated; GDD version matches the build tested.

## Common mistakes

- **The 80-page GDD nobody reads.** Fix: one-pager + short linked pages; tables over prose; delete stale pages.
- **"Like Game X but better."** Leads to cloning and no identity. Fix: describe feelings and verbs; originality check section.
- **Numbers in prose.** Designers change the doc, code keeps the old value. Fix: one tuning table that code reads or mirrors.
- **Testing with friends and the team.** They know the controls and are polite. Fix: recruit target players; never explain the game while they play.
- **Asking "Did you like it?"** Gets politeness. Fix: observe behaviour, ask about specific moments, use rating scales plus "why".
- **Treating every comment as a request.** Players report symptoms well and prescribe fixes badly. Fix: find the cause behind the comment; decide as a designer.
- **Bugs drown design notes.** Fix: separate tags and separate lists; fix blocker bugs before the next round so they don't mask design issues.
- **Economy tuned by feel.** Inflation appears by hour 10. Fix: faucet/sink spreadsheet per hour; check with playtest metrics.

## Verify before done

1. Re-read the one-pager against the intake answers; each answer is reflected.
2. Trace 3 random features to a pillar and to tuning values.
3. Run `python3 scripts/playtest_summary.py` on the round's notes and include the output table.
4. Confirm the originality check lists searches made and their dates.
5. Check the change log has an entry for every decision taken from the playtest.

## Handover

- `docs/gdd/00-one-pager.md`, `docs/gdd/*.md` (pillars, loop, mechanics, progression, economy, levels, originality, accessibility, scope), `docs/gdd/tuning.csv`, `docs/gdd/CHANGELOG.md`.
- Playtest kit: `playtest/script.md`, `playtest/observation-sheet.csv`, `playtest/survey.md`, raw notes, summary with ranked actions.

## Examples

1. "Write a one-page GDD for a cozy farming game set on a floating island." → One-pager with pitch options, 3 pillars, core loop diagram, scope for a 2-person team, originality notes.
2. "Design the economy for my idle game so coins don't inflate." → Faucet/sink table per hour, upgrade cost curve, prestige reset rules, simulated first 20 hours.
3. "Plan a playtest for my platformer's first level." → Questions, recruit criteria, think-aloud script, observation sheet, 6-question survey, metrics list, analysis template.
4. "Here are my playtest notes, what should I change?" → Tagged and counted findings, bugs separated, top 5 design changes with reasons, GDD change-log entries.

## References

- `references/gdd-template.md`: one-pager and living GDD page templates; read at steps 1–9.
- `references/playtesting.md`: protocols, scripts, survey questions, metrics, analysis; read at steps 10–11.
- `references/sources.md`: all URLs used.
- `scripts/playtest_summary.py`: tallies tagged playtest notes into a ranked table.
