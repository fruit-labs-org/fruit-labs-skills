# Interpreting performance results

## Percentiles
- p50 (median): typical request. p95: 1 in 20 is slower. p99: 1 in 100 is slower; at 100 req/s that's one slow user experience every second.
- A page that makes 30 requests will hit the p99 of at least one request on many loads; tail latency adds up.
- Never average percentiles across runs or endpoints; recompute from raw data or compare the same metric per run.

## Patterns
| Pattern | Likely meaning |
|---|---|
| Latency flat, throughput rises with load | Healthy headroom |
| Throughput plateaus, latency climbs | Saturation (CPU, DB connections, thread pool, rate limit) |
| Errors jump at a load level (502/503/504) | Upstream timeouts, pool exhaustion, autoscaling too slow |
| Latency slowly rises over a soak | Memory leak, growing tables/indexes, log/disk growth, connection leak |
| p99 spikes periodically | GC pauses, cron jobs, cache expiry stampede |
| Errors 429 | You hit a rate limiter (expected? whitelist the test or lower load) |
| Good server times, bad LCP | Front-end: render-blocking resources, image priority |

## Baseline comparison
Same script, same data volume, same environment size, same time of day if shared. Report delta in % for p95, p99, error rate, throughput. A > 10% p95 regression at the same load is worth investigating; set the exact tolerance in the plan.

## Report (plain bulleted list, paste-ready)
- Question: can staging handle 100 req/s with p95 < 300 ms and < 1% errors?
- Answer: yes up to 140 req/s; at 160 req/s p95 reached 1.2 s (DB connections at max)
- Build/commit: `<sha>` on `<env>` (`https://staging.example.com`), date
- Thresholds: http_req_failed 0.2% ✓, p95 240 ms ✓, p99 610 ms ✓, checks 99.9% ✓
- vs baseline (release `<prev>`): p95 +6%, p99 +3%, errors unchanged
- Bottleneck hypothesis: DB pool size 20; queries on `<endpoint>` 40% of DB time
- Front-end (median of 5 mobile Lighthouse runs): LCP 2.1 s, CLS 0.03, TBT 180 ms
- Next: raise pool size + index, rerun stress; schedule 4 h soak
