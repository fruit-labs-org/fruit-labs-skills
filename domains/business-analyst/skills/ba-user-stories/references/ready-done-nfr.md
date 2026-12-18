# Definition of ready, definition of done, NFR criteria

## Definition of ready (story may enter a sprint)
- [ ] Specific role, want, and business outcome stated
- [ ] Trace to requirement ID(s)
- [ ] Acceptance criteria written with concrete values, incl. error and boundary cases
- [ ] Open questions answered (no red cards left)
- [ ] Dependencies identified and available (APIs, data, designs, decisions)
- [ ] Applicable NFR criteria attached or covered by DoD
- [ ] Sized by the team and within the size limit
- [ ] UX/design artefact linked if there is UI
- [ ] Test data needs known (no real personal data)

Use the DoR as a conversation checklist, not a gate that blocks all work: a missing design may be fine if the team agrees.

## Definition of done (increment is releasable)
- [ ] All acceptance criteria pass; automated where the team automates
- [ ] Code reviewed; static checks clean
- [ ] Unit/integration tests added; build green
- [ ] Cross-cutting NFRs met (performance budget, security checks, accessibility target such as WCAG 2.2 AA where applicable)
- [ ] Documentation/help/release notes updated
- [ ] Deployed to a test environment; product owner accepted
- [ ] RTM updated: story -> test cases -> results

## NFR criteria phrasing (with numbers)
Use ISO/IEC 25010 product quality characteristics as the checklist (see ba-requirements-documents).
- Performance: "The search results return in 2 s or less for 95% of requests at 200 concurrent users."
- Capacity: "Import accepts files up to 50,000 rows."
- Availability: "Service available 99.5% per calendar month excluding announced maintenance."
- Security: "Only users with role Approver can approve; other roles receive 'not authorised' and the attempt is logged."
- Privacy: "Exports exclude date of birth and national ID fields."
- Accessibility: "All form fields have programmatic labels and are operable by keyboard."
- Audit: "Every status change records user, timestamp (UTC) and previous value."
- Recoverability: "Data loss after a failure is at most 15 minutes of transactions (RPO), service restored within 4 hours (RTO)."

Where to put them:
- Applies to one story -> acceptance criterion on that story.
- Applies everywhere -> DoD.
- Needs dedicated work (e.g. load testing setup) -> its own technical story, scheduled, traced to the NFR.
