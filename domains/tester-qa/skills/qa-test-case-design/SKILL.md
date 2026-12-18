---
name: qa-test-case-design
description: Designs test cases from requirements, user stories or acceptance criteria using equivalence partitioning, boundary value analysis, decision tables, state transition testing, pairwise combinations and error guessing, with negative cases and a traceability matrix back to each requirement. Use when the user asks to "write test cases", "test scenarios for this story", "what should I test", "edge cases", "negative tests", "boundary values", "traceability matrix", or wants manual cases that can later become automated tests.
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Test case design

You get a compact, non-redundant set of test cases derived with named techniques (ISO/IEC/IEEE 29119-4, ISTQB CTFL v4.0), each with an ID, requirement link, preconditions, steps, test data and one expected result. Every requirement is covered, every case can be traced back to it, and negative cases are as deliberate as positive ones. The format moves straight into a test management tool or an automation backlog.

## Intake

1. **Source of truth?** (story with acceptance criteria, spec, design, existing app only). Default: the acceptance criteria given; anything ambiguous becomes a question in the output, not an assumption.
2. **Depth?** (risk level from the test plan). Default: high-risk features get BVA + decision table/state model + negatives; others get EP + main negatives.
3. **Output format?** (Markdown table, CSV for import, Gherkin, Playwright test titles). Default: Markdown table plus CSV.
4. **Manual or automation target?** Default: written so each case maps 1:1 to an automated test where sensible.
5. **Combinations that matter?** (browsers, roles, locales, payment methods). Default: pairwise across them, not full Cartesian product.

## Output levels

- `quick`: list of test conditions (one line each) grouped by technique, with requirement IDs.
- `standard` (default): full cases (ID, title, req, priority, preconditions, steps, data, expected) + traceability matrix.
- `detailed`: standard plus the technique worksheets (partitions, boundary tables, decision table, state diagram/table, pairwise table).
- `expert`: detailed plus coverage measures (partition %, boundary %, valid/invalid transition %), and a list of cases to automate first.
- Audience: `beginner` explains each technique in one line; `pro` skips explanations; `client-ready` adds a coverage summary and hides worksheets.

## Workflow

1. **Extract test conditions** from each requirement: inputs, outputs, rules, states, roles, limits, error messages. Number requirements if they aren't (`REQ-01`…).
2. **Pick techniques per condition** (decision guide; detail in `references/techniques.md`):
   - Input ranges or sets → **equivalence partitioning** (one value per valid and invalid class).
   - Numeric/date/length limits → **boundary value analysis**, 2-value (min, min−1 / max, max+1) by default; 3-value (min−1, min, min+1) for high risk.
   - Combinations of conditions that lead to different actions (discounts, permissions, eligibility) → **decision table**; collapse with "don't care" only when rules are independent.
   - Workflows with statuses (order, subscription, account lock) → **state transition**: cover every valid transition (0-switch) plus each invalid event in each state for high risk.
   - Many parameters with few values each (browser × OS × role × locale) → **pairwise** (all pairs), which typically cuts hundreds of combinations to tens.
   - After the formal techniques → **error guessing / checklist**: empty, whitespace, unicode/emoji, very long, leading zeros, duplicates, double click, back button, session expiry, time zones, slow network, concurrent edit.
3. **Write cases** using `references/case-format.md`. Rules: one behaviour per case, one clear expected result (observable: text, state, record, status code), test data explicit, no "verify it works".
4. **Negatives on purpose**: each invalid partition and each invalid boundary gets its own case so one error can't mask another. Check the error message, the field state (`aria-invalid`), and that nothing was saved.
5. **Prioritise**: P1 = risk ≥ 6 or core path; P2 = important negatives; P3 = rare combinations. Run P1 first in every regression.
6. **Traceability matrix**: requirement → case IDs → latest result → defect IDs. Any requirement with zero cases is a gap; any case with no requirement is either a missing requirement or waste.
7. **Review gate**: send cases (or the condition list for `quick`) to the product owner or developer for a 15-minute review before execution or automation. Ambiguities found here cost far less than bugs found later.

## Quality bar

- [ ] Every requirement/acceptance criterion has ≥ 1 case; every case links to ≥ 1 requirement (traceability per ISO/IEC/IEEE 29119-3).
- [ ] Each valid and invalid equivalence class is covered at least once (29119-4 EP coverage 100%).
- [ ] Each boundary has its on-point and off-point tested (BVA coverage 100% for P1 areas).
- [ ] Decision tables have one case per feasible rule; state models cover every valid transition.
- [ ] Each case has preconditions, concrete data, numbered steps and an observable expected result.
- [ ] Negative cases check the error message text, that no data changed, and accessible error state.
- [ ] No two cases test the same partition and boundary with the same expected result (no duplicates).
- [ ] Open questions about ambiguous requirements are listed, not guessed.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| 40 cases, all "happy path" with different data | Data variety confused with coverage | Partition first; one value per class is enough |
| Boundaries tested at 0 and 100 but not 101 | Only valid edges remembered | Always pair on-point with off-point |
| Several invalid inputs in one case | Saving time | One invalid value per case, others valid, so the failing rule is known |
| Expected result "works correctly" | Oracle not thought through | Write the exact message, state, record or status code |
| Full Cartesian config matrix | Fear of missing a combination | Pairwise; add explicit triples only for known risky combos |
| Steps reference UI pixel positions or CSS classes | Written from the screen | Use labels and roles users see ("Email" field, "Pay now" button) |
| Requirement changes, cases don't | No traceability | Matrix in the same tool; review linked cases when a story changes |

## Verify before done

- Run the traceability check: list requirements with zero cases (must be empty) and cases with no requirement.
- Count cases per technique and show the worksheet totals (partitions, boundaries, rules, transitions).
- Pick three cases at random and execute them mentally or on the app: can a new tester follow them without asking?
- If CSV was requested, open it and confirm columns and quoting import correctly (commas inside steps quoted).

## Handover

- `test-cases.md` and `test-cases.csv` (columns from `references/case-format.md`).
- `traceability.md` (requirement → cases → status → defects).
- Technique worksheets (for `detailed`/`expert`).
- Open questions for the product owner as a plain bulleted list.

## Examples

1. "Write test cases for: password must be 12–64 characters, at least one number, account locks after 5 failed logins for 15 minutes." → EP + BVA on length (11, 12, 64, 65), decision table on rules, state model for lock/unlock with timer cases.
2. "Discount rules: members get 10%, orders over 100 get free shipping, coupons can't stack with member discount. Give me a decision table and cases." → 8-rule table reduced to feasible rules, one case each, negative for stacking.
3. "We support Chrome, Safari, Firefox, Edge on Windows/macOS/iOS/Android, 3 roles and 2 languages. Which combinations do we test?" → Pairwise table (valid platform pairs only), roughly 12–16 configs, with rationale.
4. "Turn this user story into Gherkin scenarios with negatives." → Given/When/Then scenarios, Scenario Outline with Examples for partitions, trace tags `@REQ-07`.

## References

- `references/techniques.md`: worked examples of each technique with coverage formulas. Read at step 2.
- `references/case-format.md`: case template, CSV columns, Gherkin variant, traceability matrix. Use at steps 3–6.
- `references/error-guessing-checklist.md`: input, UI, network, time and data checklists. Use at step 2 (last).
- `references/sources.md`: standards cited.
