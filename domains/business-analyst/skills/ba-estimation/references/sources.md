# Sources

Checked 2026-12-18.

- Three-point estimation (PERT and triangular means, SD = (b-a)/6, sums of variances, normal approximation needs ~20-30 tasks, independence assumption): https://en.wikipedia.org/wiki/Three-point_estimation
- Program evaluation and review technique (US Navy Polaris, public 1958; te = (o+4m+p)/6; critical path can shift with durations): https://en.wikipedia.org/wiki/Program_evaluation_and_review_technique
- Cone of uncertainty (Boehm 1981 "funnel curve", McConnell; up to 4x either way early; narrows only through decisions): https://en.wikipedia.org/wiki/Cone_of_Uncertainty
- COCOMO (COCOMO II developed 1995, published 2000, successor to COCOMO 81): https://en.wikipedia.org/wiki/COCOMO
- Python `statistics.NormalDist` (inv_cdf used by the script): https://docs.python.org/3/library/statistics.html
- Python `random.betavariate` / `random.triangular` (Monte Carlo sampling): https://docs.python.org/3/library/random.html

## Tested locally
- `python3 -m py_compile scripts/pert_estimate.py` passed (Python 3.9).
- `python3 scripts/pert_estimate.py examples/tasks.example.csv --mc 20000 --seed 42` printed TOTAL expected 77.5, SD 5.0; normal P50/P80/P90 = 77.5/81.7/83.9; Monte Carlo P50/P80/P90 = 77.3/82.0/84.4.
- Error paths tested: O > M rejected with a line number; existing `--out` file refused (not overwritten).

## Not verified online this session
- Merge bias (PERT underestimates when parallel paths join) is standard scheduling literature; the PERT page fetched shows critical-path shifts but does not name merge bias.
- BABOK v3 estimation technique variants are from the guide text; not re-checked online.
- The "6 productive hours/day, 70-80% availability" defaults are practitioner assumptions, not a standard; always confirm with the team.
- The python.org doc URLs were not fetched this session; functions were exercised by the test run.
