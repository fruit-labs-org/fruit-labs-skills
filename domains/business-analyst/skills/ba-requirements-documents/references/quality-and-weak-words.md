# Requirement quality, weak words, NFR prompts, MoSCoW

## ISO/IEC/IEEE 29148:2018 characteristics
Individual requirement: necessary, appropriate, unambiguous, complete, singular, feasible, verifiable, correct, conforming.
Set of requirements: complete, consistent, feasible, comprehensible, able to be validated.
Use them as the review columns: one finding per requirement per failed characteristic.

## Weak words and rewrites
| Weak | Problem | Rewrite towards |
|---|---|---|
| fast, quick, responsive | No threshold | "within 2 s for 95% of requests at <load>" |
| easy, user-friendly, intuitive | Subjective | "a first-time user completes <task> in under 3 min without help in usability test (n=5)" |
| flexible, scalable, extensible | No measure | "supports 3x current volume (<n>/day) without code change" |
| robust, reliable | No measure | availability %, MTBF, recovery time |
| secure | Unbounded | named controls: role-based access, encryption at rest, audit log, OWASP ASVS level |
| support, handle, process | Verb hides behaviour | say exactly what the system does with it |
| etc., and so on, including but not limited to | Open list | complete the list or reference a controlled list |
| and/or | Two requirements | split |
| as appropriate, if necessary, where possible | Optional in disguise | state the condition or make it "may" |
| minimise, maximise, optimise | No end point | target value |
| some, several, many, most | Unquantified | number |
| normally, usually, generally | Hides the exception | state the rule and the exception |
| TBD, TBC | Incomplete | owner + due date, or remove |
| should (in a "shall" document) | Ambiguous strength | pick shall/should per convention |
| state-of-the-art, best-in-class | Marketing | measurable criterion |
| not, never (negative requirement) | Hard to verify | state the positive behaviour where possible |

## ISO/IEC 25010 product quality model: NFR prompts
The current edition lists nine characteristics (the 2011 edition had eight; usability became interaction capability, portability became flexibility, safety was added).
| Characteristic | Sub-characteristics | Ask |
|---|---|---|
| Functional suitability | completeness, correctness, appropriateness | Are calculations specified with rounding and examples? |
| Performance efficiency | time behaviour, resource utilisation, capacity | Response time at percentile and load; batch windows; data volumes |
| Compatibility | co-existence, interoperability | Which systems, which formats/APIs, which versions? |
| Interaction capability | appropriateness recognisability, learnability, operability, user error protection, user engagement, inclusivity, user assistance, self-descriptiveness | Accessibility target (e.g. WCAG 2.2 AA), languages, devices, training time |
| Reliability | faultlessness, availability, fault tolerance, recoverability | Availability %, RPO/RTO, behaviour when a dependency fails |
| Security | confidentiality, integrity, non-repudiation, accountability, authenticity, resistance | Roles, data classification, audit, authentication, retention/deletion |
| Maintainability | modularity, reusability, analysability, modifiability, testability | Logging, config vs code, test environments |
| Flexibility | adaptability, scalability, installability, replaceability | Growth, new regions, deployment targets, vendor exit |
| Safety | operational constraint, risk identification, fail safe, hazard warning, safe integration | Can the system cause harm to people, property or environment? Safe state? |

## MoSCoW
- Must: without it the release is a failure (legal, safety, core purpose). Test: "Would we cancel the release if this is missing?"
- Should: important, painful to leave out, workaround exists.
- Could: desirable, first to drop.
- Won't (this time): agreed out of this release; keeps it visible.
Balance rule of thumb from DSDM: keep Musts at or below about 60% of effort so Shoulds/Coulds act as contingency (not verified online this session; see sources).

## Review checklist for the whole document
- [ ] Every requirement: ID, statement, priority, source, rationale, verification method
- [ ] No duplicate or conflicting statements (search for the same noun + verb)
- [ ] Glossary covers every acronym and status value; one term per concept
- [ ] Every Must has an acceptance measure
- [ ] Out-of-scope list present and specific
- [ ] Assumptions have owners and a date to confirm
- [ ] No design detail in a BRD; no business case in an SRS
