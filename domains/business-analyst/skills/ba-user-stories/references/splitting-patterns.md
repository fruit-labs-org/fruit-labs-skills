# INVEST checks and story splitting

## INVEST (Bill Wake, 2003) as yes/no checks
| Letter | Check | If "no" |
|---|---|---|
| Independent | Can it be built and released without another unfinished story? | Combine, re-slice, or record the dependency explicitly |
| Negotiable | Does it describe the need, leaving the how to the team? | Remove UI/tech prescriptions unless they are constraints |
| Valuable | Would a user or the business notice and care when it ships? | Merge with the story that delivers the value, or re-slice vertically |
| Estimable | Can the team size it with today's knowledge? | Spike (time-boxed) or more refinement |
| Small | Fits the team's limit (default: half a sprint, 1-2 people)? | Split with the patterns below |
| Testable | Are there acceptance criteria someone else can execute? | Write rules + examples |

## Splitting patterns (try in this order)
Source: the Humanizing Work guide to splitting user stories (Lawrence). Each slice must still be vertical (UI to data) and valuable.

1. **Workflow steps** - deliver a simple end-to-end path first, add middle steps and special cases later.
   - "Publish article" -> publish directly; then add editor review; then legal review.
2. **Business rule variations** - one story per rule.
   - "Apply discounts" -> percentage discount; fixed discount; buy-X-get-Y; expiry rules.
3. **Variations in data** - start with the common data, add variants.
   - "Accept addresses" -> domestic; international; PO boxes.
4. **Simple/complex** - simplest version first; each complication becomes its own story.
5. **Operations (CRUD)** - "manage X" -> create, view, edit, delete/archive.
6. **Data entry methods / interface** - plain form first, rich UI (autocomplete, drag-drop) later.
7. **Defer performance (or other NFRs)** - make it work, then make it fast/scale. Only if the slow version is still useful and the NFR story is scheduled.
8. **Major effort** - when the first of several similar items carries most effort, do one first; the rest become small.
9. **Spike** - last resort: a time-boxed investigation with a question and an output, then re-split.

Meta-pattern: find the core complexity, list its variations, reduce to a single complete slice through it.

## Anti-patterns
- Splitting by layer (UI / API / DB) or by role in the team (design / dev / test).
- "Part 1 / Part 2" with no value in part 1.
- Splitting off all error handling to "later" - error paths are usually where the business rules live.

## Example mapping (per story, ~25 minutes)
- Yellow: the story. Blue: rules (each becomes a Rule or criterion). Green: concrete examples per rule (each becomes a Scenario). Red: questions (block ready until answered).
- Signals: many blue cards = split by rule; many red = not ready; no green = criteria will be vague.
