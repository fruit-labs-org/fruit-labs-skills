# SLOs and burn-rate alerting

## SLI recipes (good events / valid events)
| Journey | SLI | Data source |
|---|---|---|
| Page or API availability | requests with status < 500 ÷ all requests (exclude health checks and bots if possible) | load balancer, CDN or app metrics |
| Latency | requests faster than X ms ÷ all requests (X from product: e.g. 300 ms API, 1 s page) | histogram metrics |
| Journey success | successful synthetic runs ÷ all runs | synthetic checker |
| Freshness (batch, queues) | records processed within N min ÷ all records | job metrics |

- Prefer measuring close to the user (CDN or load balancer) over the app itself. An app that's down doesn't report its own errors.

## Error budget
- Budget = 1 − SLO. At 99.9% over 30 days, that's 0.1% of requests, or about 43 minutes of full downtime.
- Burn rate = observed error ratio ÷ (1 − SLO). A burn rate of 1 uses the budget exactly over the window. 14.4 uses 2% of a 30-day budget in 1 hour.

## Google SRE Workbook recommended parameters (99.9% SLO)
| Budget consumed | Long window | Short window | Burn rate | Action |
|---|---|---|---|---|
| 2% | 1 h | 5 min | 14.4 | page |
| 5% | 6 h | 30 min | 6 | page |
| 10% | 3 d | 6 h | 1 | ticket |

The short window (1/12 of the long one) makes the alert reset about 5 minutes after the errors stop.

## Prometheus example
```yaml
groups:
- name: slo-checkout
  rules:
  - record: job:slo_errors_per_request:ratio_rate5m
    expr: sum(rate(http_requests_total{job="checkout",code=~"5.."}[5m]))
          / sum(rate(http_requests_total{job="checkout"}[5m]))
  - record: job:slo_errors_per_request:ratio_rate1h
    expr: sum(rate(http_requests_total{job="checkout",code=~"5.."}[1h]))
          / sum(rate(http_requests_total{job="checkout"}[1h]))
  - alert: CheckoutErrorBudgetFastBurn
    expr: job:slo_errors_per_request:ratio_rate1h{job="checkout"} > (14.4*0.001)
      and job:slo_errors_per_request:ratio_rate5m{job="checkout"} > (14.4*0.001)
    labels: {severity: page}
    annotations:
      summary: "Checkout burning error budget 14x"
      runbook_url: "https://<wiki>/runbooks/checkout-errors"
```
- Add the 6 h/30 m and 3 d/6 h pairs the same way.
- Low-traffic services: burn-rate maths gets noisy when there are few requests. Add synthetic traffic, or alert on consecutive synthetic failures instead.

## Alert rules of thumb
- Page only when a human must act **now**, on a symptom users feel. Everything else becomes a ticket or a dashboard.
- Every alert has `summary`, `runbook_url` and an owner.
- Review alerts monthly. Delete the ones that fired without needing action.
- On-call load: Google SRE targets at most about 2 incidents per 12-hour shift so each one gets proper follow-up.

## Tools (choose what's already in use)
- **Metrics and alerts:** Prometheus + Alertmanager + Grafana, or the hosting provider's built-in metrics.
- **Traces and logs:** OpenTelemetry SDK → OTLP → any compatible backend.
- **Uptime and synthetic:** any external checker with multi-region probes and content assertions.
- **Status page:** a hosted status page on a **different** provider and domain from the app.
