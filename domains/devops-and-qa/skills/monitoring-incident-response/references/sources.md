# Sources (checked 2026-12-18)

- Google SRE Workbook, Alerting on SLOs (multiwindow multi-burn-rate table, Prometheus expression): https://sre.google/workbook/alerting-on-slos/
- Google SRE Workbook, Incident response (IC, Ops lead, Comms lead): https://sre.google/workbook/incident-response/
- Google SRE book, Managing incidents: https://sre.google/sre-book/incident-response/
- Google incident management guide: https://sre.google/resources/practices-and-processes/incident-management-guide/
- Google SRE book, Monitoring distributed systems (four golden signals, symptoms vs causes): https://sre.google/sre-book/monitoring-distributed-systems/
- Google SRE book, Being on-call (on-call load): https://sre.google/sre-book/being-on-call/
- Google SRE book and workbook, Postmortem culture: https://sre.google/sre-book/postmortem-culture/ and https://sre.google/workbook/postmortem-culture/
- Prometheus alerting practices (alert on symptoms): https://prometheus.io/docs/practices/alerting/
- Grafana, multi-window multi-burn-rate alerts: https://grafana.com/blog/how-to-implement-multi-window-multi-burn-rate-alerts-with-grafana-cloud/
- OpenTelemetry documentation: https://opentelemetry.io/docs/

## Notes
- The severity table, update cadence and 5-day postmortem deadline are common industry practice, adapted for small teams. They aren't a formal standard.
- The "about 2 incidents per 12 h shift" figure is from the SRE book's on-call chapter. Treat it as a guideline.
