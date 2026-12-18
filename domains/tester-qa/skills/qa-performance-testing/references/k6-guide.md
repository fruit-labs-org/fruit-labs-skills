# k6 guide

## Test types (Grafana k6 testing guides)
| Type | Load | Duration | Answers |
|---|---|---|---|
| Smoke | minimal | seconds–minutes | Does the script work? |
| Average-load | expected normal/peak | 5–60 min | Do we meet targets at normal load? |
| Stress | above average | 5–60 min | How does it degrade above peak? |
| Soak | average | hours | Leaks, pool exhaustion, disk/log growth? |
| Spike | very high, sudden | a few minutes | Survive and recover from a burst? |
| Breakpoint | ramps until failure | as needed | Where is the capacity limit? |

## Executors (exact names)
- `shared-iterations`, `per-vu-iterations`: fixed amount of work (data processing, one pass over a list)
- `constant-vus`, `ramping-vus`: closed model, N users looping; use for "N concurrent users" questions and spikes
- `constant-arrival-rate`, `ramping-arrival-rate`: open model, iterations started per `timeUnit`; use for throughput targets. Options: `rate`/`startRate`, `timeUnit` (default `1s`), `preAllocatedVUs` (required), `maxVUs`, `stages` (`{ target, duration }`)
- If k6 reports `dropped_iterations`, it ran out of VUs: raise `preAllocatedVUs`/`maxVUs` or the system is too slow.

## Thresholds
```js
thresholds: {
  http_req_failed: ['rate<0.01'],
  http_req_duration: ['p(95)<300', 'p(99)<800'],
  'http_req_duration{type:api}': ['p(95)<300'],     // sub-metric by tag
  checks: ['rate>0.99'],                            // checks alone don't fail the run
  http_req_duration: [{ threshold: 'p(99)<3000', abortOnFail: true, delayAbortEval: '1m' }],
}
```
(one key per metric in real code; shown together here for syntax). Any failed threshold makes k6 exit non-zero, which fails CI.

## Options and CLI
- `vus` + `duration` = shortcut for a single `constant-vus` scenario; `stages` = shortcut for `ramping-vus`
- `k6 run -e BASE_URL=https://staging.example.com script.js` → `__ENV.BASE_URL` (`-e` passes variables, not options)
- `--summary-export=summary.json` (k6 run only; docs prefer `handleSummary()` for custom output)
- `--out` for streaming results to outputs (JSON/CSV/cloud). Note k6 v2.4 deprecates the built-in InfluxDB and Prometheus remote-write outputs (removal planned in v3).
- `insecureSkipTLSVerify: true` only for self-signed staging certificates.

## Realistic data
- `import { SharedArray } from 'k6/data'` to load users/products once and share across VUs.
- Vary IDs and search terms; otherwise caches make results look better than reality.
- Test accounts dedicated to load testing; credentials via env vars (`LOAD_USER_PASSWORD`), never in the script.

## Sizing the workload
- Throughput target (req/s) = peak-hour requests ÷ 3600 × peak factor (typically 2–3 for minute-level bursts).
- Little's law for concurrent users: concurrency ≈ arrival rate × (response time + think time).
- Ramp up over minutes, not seconds (except spike tests), so autoscaling and caches behave realistically.
