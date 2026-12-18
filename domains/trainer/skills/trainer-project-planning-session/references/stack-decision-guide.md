# Stack choice decision guide

Choose the stack on fit, not fashion. Score every option on the same criteria, and write a decision record.

## Criteria (in priority order for a small studio)

1. **Team skill.** Can the people building it ship in this stack today? Learning a new stack on a client deadline is a risk; add hours for it explicitly.
2. **Client maintenance.** Who runs it after handover? A client with no developers needs a CMS or a managed platform, not a custom backend.
3. **Hosting and data constraints.** Region, data residency, existing cloud contracts, budget band for running effort.
4. **Requirements fit.** Real-time? Offline? Heavy content? Complex permissions? Integrations?
5. **Ecosystem maturity.** Active releases, security patches, documentation, hiring pool.
6. **Exit cost.** How hard is it to move off this platform later? This is the lock-in question.

## Use X when… (by project type)

| Situation | Usually fits | Avoid when |
|---|---|---|
| Marketing site, content-heavy, client edits often | A CMS or static site generator with a headless CMS | Complex app logic is needed |
| Small business site, no tech staff | Managed site builder or a well-supported CMS | Custom integrations are core |
| Web app with accounts, dashboards, CRUD | A mainstream full-stack framework the team knows, plus a managed relational database | The team doesn't know it and the deadline is tight |
| Internal tool, few users, fast | Low-code/no-code or an admin-panel framework | Data must stay on-premises, or the logic is complex |
| Mobile app, one platform, device features | Native (Kotlin/Compose or Swift/SwiftUI) | Both platforms are needed on a small budget |
| Mobile app, both platforms, standard UI | Cross-platform (Flutter or React Native) | Heavy platform-specific features |
| AI automation of a back-office task | Workflow automation platform + approved AI API with data controls; human review step | Data is regulated and the vendor's data terms aren't approved |
| Video/creative series | The editor the team already masters, plus shared project templates and a review tool | Switching tools mid-project |

These are starting points. For the build detail, pass to the matching skill in this library: web-developer, mobile-developer, motion-and-audio, software-solutions.

## Scoring table

| Criterion | Weight | Option A | Option B | Option C |
|---|---|---|---|---|
| Team skill | 0.25 | | | |
| Client maintenance | 0.20 | | | |
| Hosting/data fit | 0.15 | | | |
| Requirements fit | 0.20 | | | |
| Ecosystem maturity | 0.10 | | | |
| Exit cost (5 = low) | 0.10 | | | |

Score 1–5. If two options are within 10 %, pick the one the team knows.

## Decision record (decisions/0001-stack.md)

```markdown
# 0001: Stack for <project>
Date: <date> · Status: proposed | accepted

## Context
<requirements, constraints, team, client maintenance>

## Options considered
1. <A>: pros / cons
2. <B>: pros / cons

## Decision
<A>, because <top two reasons tied to the criteria>.

## Consequences
- Positive: ...
- Negative / accepted risks: ...
- Effort impact: +<n> h for <learning/setup>, if any
- Revisit if: <trigger>
```
