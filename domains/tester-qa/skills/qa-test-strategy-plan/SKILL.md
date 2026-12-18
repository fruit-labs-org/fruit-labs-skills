---
name: qa-test-strategy-plan
description: Writes a risk-based test strategy and test plan for a web app, mobile app, API or release. Covers scope, risks, test levels and types, entry and exit criteria, environments, test data, tooling, schedule and roles, aligned to ISO/IEC/IEEE 29119-3. Use when the user asks for a "test plan", "test strategy", "QA plan", "how should we test this", "what do we need to test before launch", "master test plan", or needs a plan approved before building automation.
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Test strategy and test plan

You get a short, risk-based test strategy and/or test plan that a team can approve in one review: what will be tested, how deeply, by whom, in which environment, and what "done" means. The structure follows ISO/IEC/IEEE 29119-3:2021 (test plan with an embedded test strategy) and ISTQB terminology. Every test effort is justified by a named risk, and every exit criterion is measurable.

## Intake

Ask only what changes the plan. If the user says "you decide", use the default.

1. **What is being tested and what changed?** (new product, feature, migration, redesign). Default: treat as a feature release on an existing product.
2. **What hurts most if it breaks?** (money, data loss, legal/compliance, reputation, safety). Default: payments/checkout, sign-in, data integrity first.
3. **Release date and team size for testing?** Default: 2 weeks, 1 tester plus developers writing unit tests.
4. **Platforms and environments?** (browsers, devices, OS, staging available?). Default: latest Chrome, Safari, Firefox, Edge; iOS Safari and Android Chrome; one staging environment that mirrors prod.
5. **Mandatory standards?** (WCAG 2.2 AA, OWASP ASVS level, sector rules). Default: WCAG 2.2 AA and OWASP Top 10:2025 checks for any public web app.
6. **Strategy, plan, or both?** Default: one combined document (plan with strategy section) for a single project; separate organisational strategy only if several projects share it.

## Output levels

- `quick`: one-page plan: scope, top 5 risks, test types, exit criteria, schedule (bullets).
- `standard` (default): full plan from `references/test-plan-template.md` with risk register and RACI.
- `detailed`: standard plus test-level breakdown per component, data plan, environment readiness checklist, traceability approach.
- `expert`: detailed plus organisational test strategy, metrics (defect detection percentage, escape rate), and process-improvement notes.
- Audience: `beginner` explains each term inline; `pro` uses ISTQB terms without explanation; `client-ready` removes internal jargon, adds a one-paragraph summary and an approval block.

## Workflow

1. **Strategy vs plan decision** (see table in `references/strategy-vs-plan.md`):
   - Test **strategy** = the reusable approach (how we test: levels, types, risk method, tooling, standards). Changes rarely.
   - Test **plan** = this project's application of it (what, when, who, where, exit criteria). Changes every release.
   - Small team, one product: write a plan with a "Strategy" section. Several teams or products: one organisational strategy, one plan per project.
2. **Read the test basis**: requirements, user stories, designs, API specs, previous bug reports, production incidents, analytics on most-used paths. List gaps as questions, not assumptions.
3. **Build the risk register** (`references/risk-based-testing.md`): for each feature area score likelihood (1–3) × impact (1–3). Risk 6–9 = deep testing (all techniques, automation, exploratory sessions); 3–4 = standard; 1–2 = smoke only. Write the score next to each area so reviewers can argue with numbers.
4. **Choose test levels and types per risk**: unit, integration (API/contract), system/E2E, acceptance (UAT); functional, accessibility, performance, security, compatibility, usability, migration/data, recovery. Use the matrix in `references/test-plan-template.md` §6.
5. **Set entry and exit criteria** (measurable):
   - Entry: build deployed to staging, smoke suite green, test data loaded, blocker list empty.
   - Exit: 100% of high-risk cases executed; 0 open Critical/High defects (or each accepted in writing); regression suite pass rate ≥ 98% with the failures triaged; WCAG 2.2 AA automated scan has 0 violations on key pages; performance thresholds met (see `qa-performance-testing`).
6. **Environments and data**: name each environment (local, CI, staging, prod-smoke), who owns it, refresh frequency. Test data: synthetic or masked; never copy real personal data into lower environments without a lawful basis and masking.
7. **Tooling**: pick per stack (see `qa-test-automation`): Playwright for web E2E, Vitest or Jest for JS units, pytest for Python, k6 for load, axe-core for accessibility, ZAP baseline for passive security.
8. **Schedule and roles**: milestones (plan approved, test design done, execution start, regression, go/no-go). RACI: who writes, executes, triages, signs off.
9. **Review gate**: send the plan for approval **before** building automation or running expensive tests. Record the decision and date in the plan.
10. **Report progress** during execution with the status format in `references/test-plan-template.md` §12 (plain bulleted list, paste-ready).

## Quality bar

- [ ] Every in-scope feature has a risk score; every out-of-scope item has a reason (ISO/IEC/IEEE 29119-3 test plan "scope" and "risk register").
- [ ] Each risk ≥ 6 maps to at least two test types and one named owner.
- [ ] Entry and exit criteria are numbers or yes/no facts, not "sufficient testing".
- [ ] Non-functional requirements have targets: WCAG 2.2 AA, Core Web Vitals (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at p75), OWASP Top 10:2025 checks, error budget.
- [ ] Environments, test data source and data-privacy handling are stated.
- [ ] Schedule includes regression and a retest buffer (≥ 20% of execution time).
- [ ] Approval block filled (name role, date, decision) before execution starts.
- [ ] Terms match the ISTQB glossary (defect, failure, test basis, exit criteria).

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Plan lists every test type at equal depth | No risk analysis, fear of missing something | Score risks; give low-risk areas smoke only and say so in writing |
| Exit criteria "all tests pass" | Copied from a template | Allow known, triaged, accepted defects; require 0 open Critical/High |
| Plan written after testing started | Treated as paperwork | Make plan approval the entry criterion for execution |
| No time for retest/regression | Schedule assumes zero bugs | Reserve 20–30% of execution time for fix verification and regression |
| Staging differs from prod (config, data volume, CDN) | Cost or neglect | List known differences as risks; add a prod smoke test after release |
| Real customer data copied to test | Convenient | Synthetic or masked data only; document the source |
| Strategy and plan duplicated per project | Unclear difference | Reusable strategy once; plans reference it |

## Verify before done

- Re-read the intake answers and check each one appears in the plan (scope, risks, dates, platforms, standards).
- Run the checklist above and show the ticked list.
- Check every risk ≥ 6 against the test-type matrix: no orphan risks.
- Confirm exit criteria are measurable by reading each aloud: "can a script or a person answer yes/no?"
- Show the plan to the user and ask for approval before any automation build.

## Handover

- `test-plan.md` (or `.docx` if asked) from the template, with risk register and RACI.
- `risk-register.csv` (area, likelihood, impact, score, test types, owner).
- A paste-ready summary as a plain bulleted list: scope, top risks, exit criteria, dates, open questions.

## Examples

1. "Write a test plan for our checkout redesign going live in 3 weeks." → Standard plan; checkout/payment risk 9, full regression, a11y and perf gates, go/no-go date.
2. "What's the difference between a test strategy and a test plan? We're a 4-person startup." → Decision guide; recommends one plan with a strategy section, gives a quick template.
3. "Quick QA plan for an API-only release, client-ready." → One page, contract and integration tests, error-rate exit criteria, approval block.
4. "We're migrating from MySQL to Postgres; how should we test it?" → Detailed plan centred on data migration risks: row counts, checksums, rehearsal, rollback test.

## References

- `references/strategy-vs-plan.md`: when to write which, and what goes in each. Read at step 1.
- `references/risk-based-testing.md`: scoring scale, product risk catalogue, depth per score. Read at step 3.
- `references/test-plan-template.md`: 29119-3-aligned template with status report format. Use at steps 4–10.
- `references/sources.md`: standards and docs cited.
