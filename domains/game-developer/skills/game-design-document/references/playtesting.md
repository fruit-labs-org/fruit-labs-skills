# Playtesting method

## Pick the method by question
| Question type | Method | Players per round |
|---|---|---|
| Can players understand/do X? (usability) | Moderated observation, think-aloud | 5–8 (most major usability issues show up in the first ~5; Nielsen) |
| Is it fun / which version is better? | Unmoderated play + survey with rating scales | 15+ for rough comparisons |
| Where do players drop off, how long do levels take? | Telemetry/metrics | as many as possible (beta) |
| Is it balanced at high skill? | Expert/competitive sessions + metrics | small expert group |

## Before the session
1. Write 3–5 questions as measurable goals ("≥ 80% finish level 1 in under 5 minutes").
2. Recruit target players, not the team or close friends. Record age band and experience only as needed; get consent for recording; no personal data in shared notes (use P1, P2…).
3. Build: stable, known bugs listed, debug overlay off, logging on.
4. Prepare: script, observation sheet, survey, timer, recording (screen + face cam only with consent).

## Moderator script (think-aloud)
- "We're testing the game, not you. There are no wrong answers."
- "Please say out loud what you're thinking, what you expect, what confuses you."
- During play: stay silent. If stuck > 2–3 minutes and it blocks the session goal, give the smallest hint and log it as a failure.
- Neutral prompts only: "What are you thinking now?" "What do you expect that does?" Never "Did you see the button?"
- After: ask about specific moments ("At the bridge you stopped — what was happening?").

## Observation sheet columns (`playtest/observation-sheet.csv`)
`player,timestamp,location,observation,quote,tag,severity`
- `tag`: `bug` | `usability` | `design` | `opinion`
- `severity`: 1 cosmetic, 2 minor, 3 major (slows/frustrates), 4 blocker (cannot continue)

## Survey (keep it under 3 minutes)
1. Overall, how much did you enjoy it? (1–7)
2. How clear was what you had to do? (1–7)
3. Difficulty: too easy / about right / too hard
4. Which moment was best? Why?
5. Which moment was most frustrating? Why?
6. Would you play again tomorrow? (yes/maybe/no) Why?
Optional validated instruments exist (e.g. Player Experience Inventory, Game Experience Questionnaire) when you need comparable scores across rounds; use them as published, not edited.

## Metrics to log (privacy: anonymous IDs, no personal data)
- Session start/end, level start/complete/fail with time and position of fail.
- First use of each mechanic (time to discover).
- Deaths/heatmap positions, retries per section, quits mid-level.
- Economy: currency earned/spent per minute, purchases.
- Settings changed (shows accessibility needs).

## Analysis
1. Clean notes into the sheet; one row per observation.
2. Tag and rate severity; merge duplicates (same root cause).
3. Count players affected per issue; priority = severity × players affected.
4. Bugs → bug tracker with repro steps; don't debate them in design review.
5. Usability → fix clarity first (feedback, signposting, tutorial) before changing mechanics.
6. Design → ask "which pillar does this hurt?"; decide change/keep/test-again.
7. Opinion → note trends, don't act on single opinions.
8. Write the round summary: goals vs results, top 5 issues, decisions, next round questions; log decisions in `CHANGELOG.md`.

## Bug vs design: quick test
- Game does something the rules/spec say it shouldn't → **bug**.
- Game does what the spec says, but players can't figure it out → **usability**.
- Players understand it and it works, but it's not fun / unfair / boring → **design**.
- A preference without behaviour behind it → **opinion**.
