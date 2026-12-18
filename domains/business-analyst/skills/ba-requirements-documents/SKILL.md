---
name: ba-requirements-documents
description: Writes and reviews requirement documents - BRD (business requirements document), SRS (software requirements specification) and PRD (product requirements document) - with a decision guide for which one to use, templates, requirement IDs, MoSCoW priority, glossary, NFR categories from ISO/IEC 25010, and a quality check against ISO/IEC/IEEE 29148 (necessary, unambiguous, verifiable, singular) with a weak-word list. Use when the user asks for "a BRD", "SRS", "PRD", "requirements spec", "functional specification", "review my requirements", "make these requirements testable", or "which document do I need".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-analyst
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Requirements documents: BRD, SRS, PRD

You get the right document for the audience and decision at hand, built from a proven template, with every requirement uniquely identified, prioritised, traced to a source and written to the ISO/IEC/IEEE 29148:2018 quality characteristics. Non-functional requirements are organised by the ISO/IEC 25010 product quality model so nothing important is silently missing. The document is ready for a sign-off gate before any build or estimate commitment.

## Intake
1. **What decision will this document support?** (fund the project, choose a vendor, build it in-house, align a product team). Default: approve scope before build -> BRD; build contract with a dev team or vendor -> SRS; ongoing product team -> PRD.
2. **Who reads and signs it?** Default: sponsor + process owners sign a BRD; product owner + tech lead + test lead sign an SRS; PRD is owned by the product manager and reviewed by engineering and design.
3. **Inputs available?** Default: use the requirement log from `ba-requirements-elicitation`; if none, list assumptions and gaps first.
4. **Regulated or contractual?** Default: no. If yes, use the full SRS template with numbered "shall" statements and verification methods per requirement.
5. **Agile or plan-driven delivery?** Default: agile -> BRD or PRD at epic level + user stories (`ba-user-stories`) for detail; plan-driven/vendor -> SRS.
6. **Format?** Default: Markdown with stable IDs (exports cleanly to Word/Confluence).

## Output levels
- `quick`: one-page brief: problem, goals, scope in/out, top 10 requirements, open questions.
- `standard` (default): full template for the chosen document, requirements with IDs/priority/source, glossary, NFRs by 25010 characteristic, assumptions/constraints.
- `detailed`: standard + use cases or process references, data dictionary, verification method per requirement, traceability stub.
- `expert`: detailed + 29148 review report (finding per requirement), weak-word scan output, consistency checks across sections, change-control baseline section.
- Audience: `beginner` adds a "how to read this" box; `pro` terse; `client-ready` hides review notes, plain language, glossary first.

## Workflow
1. **Pick the document** (decision guide):
   | Situation | Use | Why |
   |---|---|---|
   | Approve business case / scope before money is spent | BRD | Business outcomes, scope, business rules; no design |
   | A vendor or separate team will build to contract; regulated systems | SRS | Precise, verifiable "shall" statements, interfaces, NFRs |
   | Product team iterating on an existing product | PRD | Problem, users, success metrics, scope for a release; details in stories |
   | Small internal change | Requirement log + user stories | A full document costs more than it saves |
   Combining is fine: BRD at the start, then SRS or stories for build. Never make one document serve sponsors and developers at once; it will be too vague for one and too detailed for the other.
2. **Copy the template** from `references/templates.md` into `<doc>-v0.1.md`. Fill document control (version, status, owner role, approvers, change history).
3. **Write scope first**: in scope, out of scope (explicit), assumptions, constraints, dependencies. Out-of-scope items prevent more disputes than any other section.
4. **Write requirements** as one statement each:
   - ID scheme: `BR-` business, `SR-` stakeholder, `FR-` functional, `NFR-` non-functional, `TR-` transition, `CON-` constraint. Never reuse or renumber IDs; deleted IDs stay as "withdrawn".
   - Pattern: `[Condition] <subject> shall <action> <object> [constraint/measure].` ("When a request is submitted, the system shall notify the approver within 5 minutes.")
   - "shall" = binding; "should" = desired; "will" = statement of fact; "may" = optional. State this convention in the document.
   - Attributes per requirement: priority (MoSCoW), source, rationale, verification method (inspection, analysis, demonstration, test), status.
5. **NFRs by ISO/IEC 25010 characteristic**: functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility, safety. For each, write a measurable requirement or "not applicable because ...". See `references/quality-and-weak-words.md`.
6. **Glossary**: every domain term, acronym and status name, defined once and used consistently. Two words for one thing (customer/client/account) is a defect.
7. **Prioritise with MoSCoW**: Must (release fails without it), Should, Could, Won't (this time). If more than ~60% of effort is Must, there is no contingency; push back (DSDM guidance - see sources).
8. **Quality review** (29148): run the weak-word scan and the checklist in `references/quality-and-weak-words.md`. Fix or record each finding.
9. **Review gate**: walk-through with approvers, log comments, issue v1.0 as the baseline. From here changes go through `ba-risk-change-control`.

## Quality bar
Individual requirement (ISO/IEC/IEEE 29148:2018):
- [ ] Necessary: traces to a business need or constraint; removing it would leave a gap.
- [ ] Appropriate: right level of detail for this document (no design in a BRD).
- [ ] Unambiguous: one interpretation; no weak words.
- [ ] Complete: no TBDs without an owner and date.
- [ ] Singular: one requirement per statement (no "and/or" bundling).
- [ ] Feasible: achievable within known constraints.
- [ ] Verifiable: a test, demonstration, analysis or inspection can prove it; verification method stated.
- [ ] Correct and conforming: matches the source; follows the document's pattern and glossary.
Set of requirements:
- [ ] Complete (all 25010 characteristics considered), consistent (no contradictions or duplicate terms), feasible as a whole, comprehensible to the signers.
- [ ] Every requirement has a unique, stable ID, a MoSCoW priority and a source.
- [ ] Document control filled: version, status, approvers, change history.

## Common mistakes
- **Solutions disguised as requirements** ("shall use a dropdown"). Locks design early and invites vendor change requests. Fix: state the need; keep real constraints in the constraints section.
- **Weak words** ("fast", "user-friendly", "etc."). Untestable, so arguments at UAT. Fix: replace with numbers or remove.
- **Compound requirements** ("shall create, edit and approve orders and email the customer"). One test fails, whole line fails. Fix: split.
- **No out-of-scope list.** Stakeholders assume "obvious" features are included. Fix: explicit out-of-scope bullets, signed.
- **NFRs as an afterthought** ("system should be secure"). Fix: 25010 walk-through with numbers.
- **Everything is Must.** No room to negotiate when the estimate comes back. Fix: MoSCoW with effort balance.
- **Renumbering IDs after edits.** Breaks every trace and test reference. Fix: IDs are permanent.
- **Writing for yourself.** Unexplained acronyms. Fix: glossary + a reader test with one signer.

## Verify before done
1. Weak-word scan (show output; each hit fixed or justified):
   `grep -niwE 'fast|quick(ly)?|easy|easily|user[- ]friendly|intuitive|flexible|robust|seamless|efficient|adequate|appropriate|as needed|as appropriate|etc|and/or|some|several|many|most|usually|normally|generally|minimi[sz]e|maximi[sz]e|optimi[sz]e|support|handle|state[- ]of[- ]the[- ]art|TBD|TBC|if possible|where possible' <doc>.md`
2. Duplicate IDs: `grep -oE '\b(BR|SR|FR|NFR|TR|CON)-[0-9]+' <doc>.md | sort | uniq -d` must print only IDs that are intentionally referenced more than once (cross-refs); the definition lines must be unique.
3. Count requirements without priority or source (table columns empty) = 0.
4. Each 25010 characteristic has a requirement or a "not applicable because" line.
5. Re-read intake: document type, signers and format match.

## Handover
- `<BRD|SRS|PRD>-v1.0.md` (baseline) and the review log
- Glossary (in the document or separate `glossary.md`)
- 29148 review findings list
- Client summary as plain bullets: what's in scope, what's out, decisions needed, sign-off date requested

## Examples
1. "Write a BRD for moving our order approvals from email to the ERP. Here are the workshop notes." -> BRD v0.1 with scope, business requirements, rules, NFRs, glossary, open questions.
2. "Which do I need for an outsourced mobile app build: BRD, SRS or PRD?" -> Decision with reasons, recommended document set, and the SRS outline.
3. "Review these 40 requirements and make them testable." -> 29148 findings per requirement, rewritten statements, weak-word scan result.
4. "Turn this PRD into an SRS for a vendor." -> SRS with shall statements, interfaces, NFRs by 25010, verification methods.

## References
- `references/templates.md` - BRD, SRS and PRD templates. Read when creating a document.
- `references/quality-and-weak-words.md` - 29148 checklist, weak-word list with rewrites, ISO/IEC 25010 NFR prompts, MoSCoW rules.
- `references/sources.md` - standards and URLs.
