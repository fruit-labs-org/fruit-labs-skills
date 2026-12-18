---
name: qa-performance-testing
description: Plans, runs and interprets performance tests for authorised systems. Covers back-end load, stress, soak, spike and breakpoint tests with k6 (scenarios, executors, thresholds on p95/p99 and error rate) and front-end checks with Lighthouse, Lighthouse CI and Core Web Vitals (LCP, INP, CLS), using field vs lab data and baselines. Use when the user asks for a "load test", "stress test", "performance test", "how many users can we handle", "k6 script", "Lighthouse score", "Core Web Vitals", "page is slow", or "performance budget".
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Performance testing (k6 + Lighthouse + Core Web Vitals)

You get a performance test with a clear question, a realistic workload, pass/fail thresholds agreed before the run, a baseline to compare against, and a report that explains p95/p99 latency, error rate and throughput in plain words. Front-end results are judged against Core Web Vitals (good at p75: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1). Tools checked December 2026: k6 v2.x (v1.x still patched), Lighthouse CLI (Node 22+), Lighthouse CI `@lhci/cli` 0.18.x.

**Safety rule:** load-test only systems you own or have written authorisation to test. Never point load at production, shared hosting or third-party APIs (payment, email, maps) without written approval from the owner and the provider; a load test looks like a denial-of-service attack. Use staging, stub third parties, and agree a time window and a kill switch.

## Intake

1. **What question must the test answer?** ("Can checkout handle 3× Black-Friday traffic?", "Did release 2.4 get slower?"). Default: "Does the system meet its latency and error targets at expected peak?"
2. **Target and authorisation?** Default: staging `https://staging.example.com`, owned by the user; ask for written OK if anything else.
3. **Expected traffic?** (peak requests/s or concurrent users, from analytics/logs). Default: derive from analytics: peak hour sessions × requests per session ÷ 3600, then × 2 for headroom.
4. **Targets?** Default: API p95 < 300 ms, p99 < 800 ms; pages p95 < 800 ms server time; error rate < 1%; Core Web Vitals "good" at p75.
5. **Critical user journeys?** Default: home, search/list, product/detail, sign-in, checkout/submit.
6. **Front-end, back-end or both?** Default: both: k6 for APIs, Lighthouse for the top 3–5 templates.

## Output levels

- `quick`: k6 smoke + one average-load run, or Lighthouse on 3 URLs; bulleted results.
- `standard` (default): workload model, k6 script with scenarios + thresholds, smoke → load → stress runs, Lighthouse CI on key URLs, report with baseline comparison.
- `detailed`: standard plus soak (2–8 h) and spike, server metrics correlation (CPU, memory, DB connections, queue depth), CWV field data review.
- `expert`: detailed plus breakpoint test to find capacity, capacity model (users per instance), CI performance gates and budgets, bottleneck analysis with profiling hand-off.
- Audience: `beginner` explains percentiles and executors; `pro` raw metrics; `client-ready` leads with "yes/no, at what load" and risks.

## Workflow

1. **Write the question and thresholds first** (in the test plan). Thresholds are the pass/fail contract; agree them before running.
2. **Workload model**: list journeys with their mix (e.g. 60% browse, 25% search, 10% sign-in, 5% checkout), think time, data variety. Prefer an **open model** (`constant-arrival-rate` / `ramping-arrival-rate`: requests arrive regardless of response time, like real users) over a closed model (`constant-vus`), which slows its own request rate when the server slows and hides problems.
3. **Script** from `examples/load-test.js`: profiles `smoke`, `load`, `stress`, `spike`, `soak` as k6 scenarios; tags (`type:page`, `type:api`) with per-tag thresholds; `checks` with a `rate>0.99` threshold (checks alone don't fail a run); `abortOnFail` with `delayAbortEval` as a safety stop. Use `__ENV.BASE_URL`; secrets via `-e` from env, never hard-coded.
4. **Run in order**, stop on failure:
   - Smoke: `k6 run -e BASE_URL=https://staging.example.com -e PROFILE=smoke examples/load-test.js` (2 VUs, 1 min: proves the script).
   - Average load (5–60 min), then stress (above peak), spike (sudden burst), soak (hours at normal load), breakpoint (ramp until it breaks) as the question requires (k6 test-type guide).
   - Save results: `--summary-export=results/<profile>-<date>.json` or `handleSummary()`; record commit/version, environment size, data volume.
5. **Watch the system during the run**: CPU, memory, DB connections and slow queries, error logs, autoscaling events. Load generator CPU must stay < ~80% or the generator becomes the bottleneck.
6. **Front-end lab tests**: `npx lighthouse https://staging.example.com/ --only-categories=performance --output=json --output=html --output-path=./lh/home` (mobile emulation + simulated slow 4G and 4× CPU slowdown by default; add `--preset=desktop` for desktop). Run 3–5 times and use the median; scores vary run to run. If `npx` would download Lighthouse, ask the user first.
7. **Lighthouse CI** for regressions: `lighthouserc.json` with `collect.numberOfRuns: 5` and assertions such as `"categories:performance": ["error", {"minScore": 0.9}]`, `"largest-contentful-paint": ["error", {"maxNumericValue": 2500}]`, `"cumulative-layout-shift": ["error", {"maxNumericValue": 0.1}]` (see `references/lighthouse-cwv.md`).
8. **Field vs lab**: lab (Lighthouse) is for debugging and regression; field (CrUX/RUM, 28-day p75) is what users get and what Core Web Vitals assessments use. INP needs real interactions, so it's a field metric; in the lab use Total Blocking Time as the proxy.
9. **Interpret** (`references/interpreting-results.md`): compare against baseline, check p95 and p99 (not averages), error rate and type, throughput plateau (requests/s stops rising while latency climbs = saturation), and which tagged endpoint breached.
10. **Review gate**: share the workload model and thresholds before long soak/stress runs; share the smoke result before the full run.
11. **Report** as a plain bulleted list: question, answer, load reached, thresholds pass/fail, bottleneck hypothesis, next action.

## Quality bar

- [ ] Written authorisation for the target recorded; production excluded unless explicitly approved with a window and kill switch.
- [ ] Thresholds defined before the run (k6 `thresholds`; exit code non-zero on failure).
- [ ] Percentiles reported (p50, p95, p99), never only averages.
- [ ] Error rate (`http_req_failed`) and check pass rate reported with thresholds (< 1%, > 99% by default).
- [ ] Workload derived from real traffic data; open-model executor used for throughput targets.
- [ ] Baseline run recorded (same script, env, data) and compared.
- [ ] Core Web Vitals judged at p75 with official thresholds (LCP 2.5/4.0 s, INP 200/500 ms, CLS 0.1/0.25).
- [ ] Lighthouse lab results are medians of ≥ 3 runs with device/throttling stated.
- [ ] Load generator health checked (not saturated).

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Testing production by accident or hammering a third-party API | Copied URLs, no authorisation step | `BASE_URL` required, staging default, third parties stubbed, written approval |
| Reporting average response time | Default dashboards | p95/p99 + max; averages hide the slow tail users feel |
| Closed model (`constant-vus`) used for a "requests per second" target | It's the default | Use arrival-rate executors; size `preAllocatedVUs`/`maxVUs` |
| Checks fail but the run "passes" | Checks don't affect exit code | Add `checks: ['rate>0.99']` threshold |
| Same user/product ID for every request | Simple script | Data files (`SharedArray`), randomised IDs; otherwise caches make results unrealistically fast |
| Lighthouse score compared across machines | Lab variance | Same machine/CI runner, median of runs, compare metrics not just score |
| Lab CWV treated as the truth | Field data unknown | Check CrUX/RUM p75 too; INP is field-only |
| Load generator maxed out | Laptop on Wi-Fi | Run from a dedicated runner near the target; watch generator CPU and `dropped_iterations` |
| No baseline | "We'll compare later" | Run the same profile on the current release first |

## Verify before done

- Show the k6 end-of-test summary with threshold marks (✓/✗) and the exit code for each run.
- Show the saved JSON summary paths and the baseline comparison (old vs new p95/p99/error rate).
- For front-end: show the median of ≥ 3 Lighthouse runs (LCP, CLS, TBT, score) and the HTML report path; if field data exists, show p75 LCP/INP/CLS.
- Re-read the intake question and state the answer in one sentence with the evidence.

## Handover

- `load-test.js` (+ data files), `lighthouserc.json`, run commands in `PERFORMANCE.md`.
- Results: k6 summaries, Lighthouse HTML/JSON, graphs/screenshots of server metrics during the run.
- Report (plain bulleted list): question, answer, max sustainable load, thresholds, bottlenecks, recommended next tests.

## Examples

1. "Write a k6 load test for our API; we expect 50 requests/s at peak." → Arrival-rate scenario to 100 req/s (2× headroom), per-endpoint thresholds, smoke then load commands, report template.
2. "Our homepage feels slow on mobile. Check Core Web Vitals." → Lighthouse median of 3 mobile runs, LCP element and causes, field data check, prioritised fixes.
3. "Add performance budgets to CI so we don't regress." → Lighthouse CI config with assertions on LCP/CLS/TBT and score, GitHub Actions step, k6 smoke with thresholds on PRs.
4. "Can we survive a TV-ad spike of 10× traffic for 5 minutes?" → Spike scenario on staging (with authorisation), autoscaling observation, error-rate verdict, recovery time.

## References

- `examples/load-test.js`: k6 profiles (smoke/load/stress/spike/soak) with thresholds. Syntax-checked with `node --check`; not run (k6 isn't installed here).
- `references/k6-guide.md`: executors, thresholds, data, outputs, test types. Steps 2–4.
- `references/lighthouse-cwv.md`: Lighthouse CLI/CI flags and assertions, CWV thresholds, field vs lab. Steps 6–8.
- `references/interpreting-results.md`: percentiles, saturation patterns, report format. Step 9.
- `references/sources.md`: official docs.
