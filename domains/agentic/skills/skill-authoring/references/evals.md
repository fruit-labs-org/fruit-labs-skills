# Evaluating skills

## Contents
- Why evals first
- Trigger evals
- Quality (baseline) evals
- Grading
- Multi-model checks
- Token budget check

## Why evals first

Anthropic's skill guidance: identify gaps by running the task without a skill, build three scenarios that test those gaps, measure the baseline, write the minimum that closes them, iterate. Content that does not change an eval result is a token cost with no benefit.

## Trigger evals

File: `evals/trigger.json` (see `examples/trigger-evals.json`).
- ~10 **should-trigger** prompts: direct asks, indirect asks ("my connector writes to the wrong account"), different vocabularies (beginner and pro), with and without the skill's keywords.
- ~10 **should-not** prompts: near-misses that share words but belong to another skill or need no skill.
- Run each in a **fresh session** with the full skill set installed (competition matters). Record whether the skill loaded.
- Targets: ≥ 8/10 hits, ≤ 1/10 false hits. Fix by editing the description only: add missing phrasings, move the key use case first, add a "Do not use for …" boundary.
- Automation: the skill-creator plugin writes test cases to `evals/evals.json` and grades runs; `claude plugin eval` exists for plugin skills.

## Quality (baseline) evals

```json
{
  "skills": ["<skill-name>"],
  "query": "<a real user request>",
  "files": ["<test input files>"],
  "expected_behavior": [
    "<checkable outcome 1>",
    "<checkable outcome 2>",
    "<checkable outcome 3>"
  ]
}
```
- At least 3 tasks taken from real work. Run each twice: skill on, skill off (Claude Code `skillOverrides: {"<name>": "off"}`), fresh sessions, same model.
- Keep the outputs; grade blind if a second person or model grades.

## Grading

- Each `expected_behavior` line is pass/fail. Score = passes / total.
- Also record: tokens used, tool calls, wall time, and any harmful or wasteful action (deleted files, paid calls, unasked deploys).
- A skill earns its place if it wins on ≥ 2 of 3 tasks or prevents a harmful action the baseline took.

## Multi-model checks

Run the trigger and quality evals on a small fast model and a large one. Small models need more explicit steps; large models punish over-explanation. Aim for instructions that work on both; if not, say which models the skill was tested on.

## Token budget check

- Description: house 200–900 chars.
- `SKILL.md`: ≤ 300 lines (house). Rough token estimate: characters / 4.
- References: unlimited on disk but each file focused; nothing loads until read.
- Scripts: only their output costs tokens; keep output short and structured (`--json` for agents).
