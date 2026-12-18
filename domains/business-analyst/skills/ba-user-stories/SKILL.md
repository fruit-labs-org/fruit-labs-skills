---
name: ba-user-stories
description: Writes and reviews agile user stories with testable acceptance criteria - INVEST check, story splitting patterns, Given/When/Then scenarios in valid Gherkin (Feature, Rule, Background, Scenario, Scenario Outline with Examples), definition of ready and done, and non-functional requirements as criteria. Use when the user asks to "write user stories", "add acceptance criteria", "Given When Then", "Gherkin", "BDD scenarios", "split this epic", "story too big", "backlog refinement", "definition of ready" or "turn requirements into stories".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-analyst
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# User stories and acceptance criteria

You get backlog-ready user stories that pass INVEST, each with acceptance criteria a tester can execute without asking the author, written as rule bullets or valid Gherkin. Stories trace back to requirement IDs and carry their non-functional criteria. The result meets the INVEST checklist (Wake, 2003), the Cucumber Gherkin reference syntax, and the ISO/IEC/IEEE 29148:2018 "verifiable, unambiguous, singular" bar for each criterion.

## Intake
1. **Source material?** (requirement log, BRD, notes, an epic title). Default: use what is pasted; list assumptions for gaps.
2. **Who are the users/personas?** Default: derive roles from the material; never use a generic "As a user".
3. **Criteria format?** Default: rule-style bullets for simple stories, Gherkin for anything with business rules, calculations or multiple paths; Gherkin `.feature` files if the team automates with Cucumber/SpecFlow/Behave.
4. **Team's story size limit?** Default: fits in half a sprint for one or two developers; split anything bigger.
5. **Existing definition of ready/done?** Default: use the templates in `references/ready-done-nfr.md`.
6. **Tool?** (Jira, Azure Boards, Linear, plain markdown). Default: markdown with fields that paste into any tracker.

## Output levels
- `quick`: story statements + 3-5 bullet criteria each.
- `standard` (default): stories with ID, trace, criteria (bullets or Gherkin), NFR criteria, open questions, INVEST notes.
- `detailed`: standard + split map for each epic, `.feature` files, DoR/DoD checklist, story map by release slice.
- `expert`: detailed + example mapping per story (rules, examples, questions), risk-based test emphasis, dependencies and sequencing.
- Audience: `beginner` explains INVEST and Gherkin keywords once; `pro` is terse; `client-ready` hides internal notes and uses plain language criteria.

## Workflow
1. **Map before writing.** Lay out the user journey (backbone of activities) and place requirement IDs under each step. Stories come from the map, not from the order of the requirement list.
2. **Write the story statement.** `As a <specific role>, I want <capability>, so that <outcome/value>.` The "so that" must name a business outcome, not restate the want. Add `Trace: <BR/FR IDs>`.
3. **Run INVEST** (see `references/splitting-patterns.md` for checks):
   - Independent: can ship in any order? If not, note the dependency or re-slice.
   - Negotiable: describes the need, not the UI layout.
   - Valuable: a user or the business notices when it ships.
   - Estimable: the team can size it; if not, add a time-boxed spike.
   - Small: fits the size limit.
   - Testable: criteria below exist and are executable.
4. **Split anything too big** using patterns in order: workflow steps -> business rule variations -> data variations -> simple/complex -> CRUD operations -> data entry methods -> defer performance -> spike last. Each slice must still be a thin end-to-end piece of value (vertical), never "backend story" + "frontend story".
5. **Discover criteria with example mapping.** For each story list the rules, then 1-3 concrete examples per rule, then questions. Too many rules (> ~6) = split. Unanswered questions block "ready".
6. **Write acceptance criteria.**
   - Rule bullets: `- Rejected requests show the reason entered by the approver.`
   - Gherkin: one behaviour per Scenario; `Given` = state, `When` = one action/event, `Then` = observable outcome. Use `Rule:` to group scenarios under a business rule, `Background:` for shared Given steps (one per Feature or Rule), `Scenario Outline:` + `Examples:` table for data variations. Use concrete values ("5 failed attempts", not "too many").
   - Declarative, not UI scripts: "When the manager approves the request", not "When I click the green button at top right".
7. **Add NFR criteria** that apply to this story (performance, security, accessibility, audit, privacy). Use numbers: `Then the list loads in 2 s or less for 95% of requests`. Cross-cutting NFRs go in the definition of done instead of every story.
8. **Check against definition of ready** (`references/ready-done-nfr.md`). Stories failing it stay in refinement.
9. **Write files.** `stories.md` (all stories) and, if automating, `features/<area>.feature`, one Feature per file. Keep IDs stable.

## Quality bar
- [ ] Every story names a specific role and a business outcome in "so that" (INVEST: Valuable).
- [ ] Every story traces to at least one requirement ID; every in-scope requirement maps to at least one story.
- [ ] No story fails INVEST without a recorded reason (dependency, spike).
- [ ] Each criterion is singular, unambiguous and verifiable (ISO/IEC/IEEE 29148:2018), with concrete values.
- [ ] Gherkin uses only valid keywords: Feature, Rule, Background, Scenario/Example, Scenario Outline/Scenario Template, Examples/Scenarios, Given/When/Then/And/But, `"""` doc strings, `|` tables, `@` tags, `#` comments at line start.
- [ ] Every Scenario Outline has at least one Examples table and every `<placeholder>` matches a column.
- [ ] At most one Background per Feature or Rule; it contains only Given steps.
- [ ] Each scenario has exactly one When (one behaviour).
- [ ] Negative and boundary cases covered for each rule (limit, limit+1, empty, unauthorised).
- [ ] NFRs are stated with numbers either on the story or in the DoD.

## Common mistakes
- **"As a user, I want the system to..."** Hides who benefits and why, so priorities become guesses. Fix: real role and a measurable outcome.
- **Horizontal slices** (API story, UI story, DB story). Nothing shippable, integration risk hides until the end. Fix: vertical slices via workflow or rule splitting.
- **Criteria that restate the story** ("user can approve leave"). Fix: rules + examples with values and the failure paths.
- **UI-script Gherkin** (click, type, wait). Brittle and unreadable for business. Fix: declarative steps about intent and outcome.
- **Multiple When/Then pairs in one scenario.** Tests two behaviours; failure is ambiguous. Fix: split scenarios.
- **Background abuse.** Long Backgrounds hide context and slow tests. Fix: keep it to 1-4 Given steps that every scenario truly needs.
- **NFRs forgotten until test.** "It's slow" found in UAT. Fix: NFR criteria per story or in DoD from refinement.
- **Epic called a story.** Team can't estimate; sprint fails. Fix: if > 6 rules or > half a sprint, split.
- **Invalid keywords** ("Scenario Outline" without Examples, "Examples" placeholders that don't match). Cucumber fails to parse. Fix: run the check below.

## Verify before done
1. Coverage: list requirement IDs with no story (`grep -o 'BR-[0-9]*' requirement-log.csv | sort -u` vs the trace lines in `stories.md`). Must be empty or explained.
2. Gherkin keyword lint (no install needed):
   `grep -nE '^\s*(Feature|Rule|Background|Scenario Outline|Scenario Template|Scenario|Example|Examples|Scenarios|Given|When|Then|And|But|\*|@|#|\||"""|$)' -v features/*.feature`
   should print only free-text description lines under Feature/Rule/Scenario; anything else is a typo.
3. For each Scenario Outline, check every `<name>` appears as a column header in its Examples.
4. If the project already has Cucumber/Behave/SpecFlow, run its dry run (e.g. `npx cucumber-js --dry-run` or `behave --dry-run`) only if installed; do not install tools without asking.
5. Read three random stories aloud against INVEST and the DoR. Show the result.

## Handover
- `stories.md` (ID, statement, trace, criteria, NFRs, open questions, INVEST notes)
- `features/*.feature` when automating
- `story-map.md` with release slices
- Refinement summary for the client as plain bullets: stories ready, stories blocked (question, owner, date), splits made.

## Examples
1. "Turn these 12 requirements for a leave-approval app into user stories with acceptance criteria." -> Traced stories, criteria as bullets/Gherkin, NFR criteria, coverage check.
2. "This story is too big: 'As an admin I want to manage users'. Split it." -> Split map (CRUD + rule variations), 4-6 INVEST stories with criteria.
3. "Write Gherkin for a password-lockout rule: lock after 5 failed attempts in 15 minutes, unlock after 30 minutes or by admin." -> `.feature` with Rule, Background, Scenario Outline with boundary Examples.
4. "Give me a definition of ready and done for our team." -> Checklists adapted to the team's tools and NFRs.

## References
- `references/splitting-patterns.md` - INVEST checks and the splitting patterns with examples. Read when a story is too big or fails INVEST.
- `references/gherkin-guide.md` - valid syntax, style rules, anti-patterns. Read before writing Gherkin.
- `references/ready-done-nfr.md` - DoR/DoD templates and NFR criteria phrasing.
- `examples/account-lockout.feature` - complete example using Rule, Background, Scenario Outline.
- `references/sources.md` - URLs.
