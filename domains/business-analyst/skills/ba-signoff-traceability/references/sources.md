# Sources

Checked 2026-12-18.

- Traceability matrix (many-to-many mapping between baselined documents; forward and backward relationships; coverage counts; zero = no relationship): https://en.wikipedia.org/wiki/Traceability_matrix
- ISO/IEC/IEEE 29148:2018 requirements engineering (defines requirement attributes and characteristics; active standard): https://standards.ieee.org/ieee/29148/6937/
- IIBA BABOK Guide (Requirements Life Cycle Management is one of the six knowledge areas): https://www.iiba.org/standards-and-resources/babok/
- RACI (one accountable per deliverable): https://en.wikipedia.org/wiki/Responsibility_assignment_matrix
- MoSCoW (priority values used by the checker): https://en.wikipedia.org/wiki/MoSCoW_method

## Tested locally
- `python3 -m py_compile scripts/rtm_check.py` passed (Python 3.9).
- `python3 scripts/rtm_check.py examples/rtm.example.csv` reported 6 in-scope requirements (1 won't-have excluded), 7 tests, coverage 5/6 = 83%, verified 2/6 = 33%, Must verified 1/3 = 33%, and 6 findings (BR-004 no test, TC-099 orphan, BR-002 failed, BR-003 blocked, BR-005 not run, BR-007 no design_ref); exit 0; with `--strict` exit 1; `--release R2` on the sample exits 2 with "no rows to check".

## Not verified online this session
- BABOK v3 task names (Trace Requirements, Maintain Requirements, Approve Requirements) are from the guide text; not re-checked online.
- Sign-off wording is practitioner material, not legal text; contractual acceptance needs legal/commercial review.
