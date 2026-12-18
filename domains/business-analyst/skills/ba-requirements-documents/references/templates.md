# Templates

All three start with document control.

```
Document: <title>   ID: <DOC-ID>   Version: 0.1   Status: Draft | In review | Baselined | Superseded
Owner (role): <role>   Approvers (roles): <roles>
Change history: | Version | Date | Change | By (role) |
Conventions: "shall" = mandatory, "should" = desired, "may" = optional, "will" = fact
```

## BRD (business requirements document)
1. Executive summary (half page: problem, outcome, recommendation)
2. Business context and problem statement (with numbers: volumes, cost of the problem)
3. Business objectives and success measures (baseline -> target -> by when)
4. Scope: in scope / out of scope / future consideration
5. Stakeholders (roles, interests, RACI for sign-off)
6. Current state summary (link to as-is process map)
7. Future state summary (link to to-be process map)
8. Business requirements (BR-nnn) - table: ID | Requirement | Rationale | Priority | Source | Acceptance measure
9. Business rules (RULE-nnn) - decision tables where conditions combine
10. Stakeholder / user requirements by role (SR-nnn)
11. High-level non-functional needs (by ISO/IEC 25010 characteristic)
12. Data and reporting needs
13. Transition requirements (migration, training, parallel run, cut-over)
14. Assumptions, constraints, dependencies
15. Risks (link to risk register)
16. Glossary
17. Open questions (owner, due)
18. Approval (see sign-off wording in ba-signoff-traceability)

## SRS (software requirements specification, structure aligned with ISO/IEC/IEEE 29148 SRS content)
1. Introduction: purpose, scope, product overview, definitions, references
2. Overall description: product perspective, functions summary, user classes and characteristics, operating environment, design and implementation constraints, assumptions and dependencies
3. External interface requirements: user interfaces, hardware, software/API (with payload references), communications
4. Functional requirements, grouped by feature or use case. Per requirement:
   | ID | Statement (shall) | Rationale | Priority | Source | Verification (I/A/D/T) | Status |
5. Non-functional requirements by ISO/IEC 25010: performance efficiency, reliability, security, interaction capability (usability, accessibility), compatibility, maintainability, flexibility (portability, scalability), safety
6. Data requirements: entities, attributes, data dictionary, retention, privacy classification
7. Verification approach summary (what is tested how)
8. Appendices: use cases, state models, decision tables, traceability stub

Verification methods: Inspection (look at it), Analysis (calculation/model), Demonstration (operate it, observe), Test (controlled inputs, measured outputs).

## PRD (product requirements document)
1. Problem and evidence (user research, data, support tickets)
2. Target users / personas and jobs to be done
3. Goals and non-goals
4. Success metrics (leading and lagging, with targets) and how they will be measured
5. Scope for this release: epics and key user stories (link to backlog)
6. User experience: flows, wireframe links
7. Non-functional requirements and guardrails (performance, privacy, accessibility)
8. Dependencies, risks, open questions
9. Launch plan: rollout, experiment design, support readiness
10. Decision log

## Requirement statement patterns
- Ubiquitous: `The <system> shall <response>.`
- Event-driven: `When <trigger>, the <system> shall <response>.`
- State-driven: `While <state>, the <system> shall <response>.`
- Unwanted behaviour: `If <unwanted condition>, then the <system> shall <response>.`
- Optional feature: `Where <feature is included>, the <system> shall <response>.`
(These are the EARS patterns; see sources.)
