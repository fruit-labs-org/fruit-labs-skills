# GDD templates

## 1. One-pager (`docs/gdd/00-one-pager.md`)
```markdown
# <Working title> — one-pager (v0.1, YYYY-MM-DD)
**Pitch:** <one sentence: who you are, what you do, why it's fresh>
**Genre / camera / platforms:** <…>
**Session length:** <…>   **Target player:** <motivation, skill, where they play>
**Pillars:** 1. <…> 2. <…> 3. <…>
**Core loop:** <verb> → <feedback> → <reward> → <choice> → back
**Hook (what's new):** <the one thing no reference game does this way>
**Business model:** premium | F2P (ads/IAP) | other
**Scope:** team <n>, <months>, <levels/hours of content>
**Biggest risk + how the prototype tests it:** <…>
**Originality:** references <…>; differences <…>; title search done <date>
```

## 2. Living GDD pages (`docs/gdd/`)
| File | Contents |
|---|---|
| `01-pillars.md` | 3 pillars, each with "this means we do / we don't" |
| `02-core-loop.md` | Mermaid diagram of moment, session, meta loops |
| `03-mechanics/<name>.md` | Purpose/pillar, rules, inputs, feedback, tuning refs, edge cases, accessibility |
| `04-progression.md` | Difficulty curve, unlock order, teach→test→twist→master per mechanic |
| `05-economy.md` | Currencies, faucets, sinks, per-hour rates, price curve, odds tables if randomised |
| `06-levels/<id>.md` | Beat chart, critical path, optional areas, landmarks, greybox screenshot |
| `07-narrative.md` | Premise, characters (original), tone; optional |
| `08-art-audio-direction.md` | Original style description, palette, references by *mood* not copying |
| `09-accessibility.md` | GAG basic tier items and how each is met |
| `10-originality.md` | References, differences table, title/trademark searches with dates |
| `11-scope-milestones.md` | Must/should/could, milestones with exit criteria, risks |
| `tuning.csv` | `key,value,unit,min,max,owner,notes` |
| `CHANGELOG.md` | Dated decisions with evidence |

## Core loop diagram example
```mermaid
flowchart LR
  A[Explore room] --> B[Fight / solve]
  B --> C[Loot parts]
  C --> D[Craft upgrade]
  D --> E{Push deeper or return?}
  E -->|deeper| A
  E -->|return| F[Base: spend, unlock]
  F --> A
```

## Mechanic page template
```markdown
# Dash
Pillar: "Movement is expressive" | Status: prototype
Rules: short burst in input direction; invulnerable during frames 2–8; cooldown `dash.cooldown`.
Inputs: Shift / RB / swipe. Feedback: whoosh SFX, trail, 40 ms haptic (toggle).
Tuning: dash.distance, dash.cooldown, dash.iframes (see tuning.csv)
Edge cases: into walls, off ledges, during knockback.
Accessibility: hold-to-repeat option; reduced-motion trail.
Open questions: should dash cancel attack recovery?
```

## Economy sheet columns
`source_or_sink, currency, amount, per_action_or_minute, actions_per_hour, per_hour, unlock_hour, notes` → chart cumulative balance by hour for a casual and a heavy player; the curve should match your intended pacing (e.g. one meaningful purchase every 10–20 minutes early on — a design choice, not a rule).

## Level beat chart
| Beat | Time | Purpose | Intensity 1–5 |
|---|---|---|---|
| Intro | 0:00 | Show goal, safe space | 1 |
| Teach | 0:30 | New mechanic, no fail state | 2 |
| Test | 1:30 | Use mechanic under light pressure | 3 |
| Twist | 3:00 | Combine with old mechanic | 4 |
| Climax | 4:30 | Mastery check | 5 |
| Rest | 5:30 | Reward, breather | 1 |
