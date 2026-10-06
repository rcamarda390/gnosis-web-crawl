---
title: "Telemetry: Production Alerting Examples"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Telemetry: Production Alerting Examples."
relates_to: ["bifrost-features-telemetry", "bifrost-features-telemetry-4"]
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Telemetry: Production Alerting Examples.

## Production Alerting Examples

Configure alerts for critical scenarios using the new metrics:

**High Error Rate Alert:**

```yaml theme={null}
- alert: BifrostHighErrorRate
  # Excludes caller_* (bad model names, malformed requests) and policy_* (governance
  # refusals: budgets, rate limits, blocked models). Neither is a provider or gateway
  # failure, and policy refusals short-circuit before any provider call while still
  # counting in bifrost_upstream_requests_total — so without this they inflate both
  # sides of the ratio. provider_* and bifrost_* are what this alert is for. See the
  # error_type reference: /features/observability/prometheus#error-types
  expr: sum by (provider) (rate(bifrost_error_requests_total{error_type!~"(caller|policy)_.*"}[5m])) / sum by (provider) (rate(bifrost_upstream_requests_total[5m])) > 0.05
  for: 2m
  labels:
    severity: warning
  annotations:
    summary: "High error rate detected for provider {{ $labels.provider }} ({{ $value | humanizePercentage }})"
```

**High Cost Alert:**

```yaml theme={null}
- alert: BifrostHighCosts
  expr: sum by (provider) (increase(bifrost_cost_total[1d])) > 100 # $100/day threshold
  for: 10m
  labels:
    severity: warning
  annotations:
    summary: 'Daily cost for provider {{ $labels.provider }} exceeds $100 ({{ $value | printf "%.2f" }})'
```

**Cache Performance Alert:**

```yaml theme={null}
- alert: BifrostLowCacheHitRate
  expr: sum by (provider) (rate(bifrost_cache_hits_total[15m])) / sum by (provider) (rate(bifrost_upstream_requests_total[15m])) < 0.1
  for: 5m
  labels:
    severity: info
  annotations:
    summary: "Cache hit rate for provider {{ $labels.provider }} below 10% ({{ $value | humanizePercentage }})"
```

***

## Next Steps

* **[Prometheus Documentation](https://prometheus.io/docs/)** - Official Prometheus guides
* **[Grafana Setup](https://grafana.com/docs/)** - Dashboard creation and management
* **[Tracing](./observability/default)** - Request/response logging for detailed analysis

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
