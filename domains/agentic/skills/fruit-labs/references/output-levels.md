# Output levels

The level is a contract about depth and evidence, not about polish alone.

| Level | Scope | Evidence required | Typical use |
|---|---|---|---|
| `quick` | Outline, draft, one option | None beyond a self-read; outward actions still gated | Ideas, first look, "rough" |
| `standard` | Complete deliverable that meets the skill's quality bar | The skill's "Verify before done" output | Default for most work |
| `detailed` | Deliverable plus rationale, alternatives considered, risks | Verification plus a short decision log | Work others will maintain |
| `expert` | Production-grade, every standard in the quality bar checked | Full test/validation output, review by a second agent | Client launches, paid deliverables |

## Choosing

- Words like "rough", "draft", "ideas", "just" → `quick`.
- Words like "client", "launch", "production", "publish", "final" → `expert`.
- A deadline under an hour with no client → `quick` or `standard`.
- If unsure, use `standard` and say which items `expert` would add.

## Audience switch

- `beginner`: explain terms the first time, add "why" notes and next learning steps.
- `pro`: terse, commands and decisions only.
- `client-ready`: no internal notes, no tool chatter, a one-page summary on top, consistent branding.

## Passing the level along a chain

Write it in the plan header and in every hand-off note:
`Level: standard · Audience: client-ready · Brand: brand/tokens.json`.
A downstream skill may raise the level for its own step (for example store submission is
always checked fully) but never lowers it silently.
