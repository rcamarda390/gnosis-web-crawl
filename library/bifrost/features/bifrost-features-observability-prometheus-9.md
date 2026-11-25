---
title: "Prometheus: Agent Gateway"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prometheus: Agent Gateway."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-8.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prometheus: Agent Gateway.

## Agent Gateway

The bifrost_a2a_client_operation_duration_seconds histogram records one observation per completed A2A operation. Its _count series gives operation volume, _sum gives total duration, and _bucket supports latency percentiles. Duration is in seconds and prefers the gateway's measured operation latency.

Labels are operation, method, upstream_transport, error_type, and the available virtual-key, team, customer, business-unit, and project IDs and names. Successful operations have an empty error_type; failures use the recorded error type or _OTHER. Task, message, and session IDs are excluded from labels.

```promql theme={null}
# Operation volume
sum by (operation) (bifrost_a2a_client_operation_duration_seconds_count)

# Failed operations
sum by (operation, error_type) (
  bifrost_a2a_client_operation_duration_seconds_count{error_type!=""}
)

# p95 duration over five minutes
histogram_quantile(0.95,
  sum by (le, operation) (
    rate(bifrost_a2a_client_operation_duration_seconds_bucket[5m])
  )
)
```

Prometheus exports metrics only. Request and response bodies, artifacts, stream events, and raw payloads belong in the trace or log connectors. A2A metrics use the existing scrape or Push Gateway setup without additional A2A configuration.

See [Agent Gateway observability](https://docs.getbifrost.ai/features/agent-gateway/observability.md#export-to-observability-connectors) for operation coverage and the other export formats.

## Troubleshooting

### Push Gateway Connection Failed

```
failed to push metrics to push gateway: connection refused
```

* Verify the Push Gateway URL is correct and reachable from Bifrost
* Check firewall rules between Bifrost and Push Gateway
* Ensure Push Gateway is running: curl http://pushgateway:9091/metrics

### Metrics Not Appearing

* Verify the telemetry plugin is enabled (required for metrics collection)
* Check Bifrost logs for push errors
* Verify Prometheus is scraping the Push Gateway with honor_labels: true

### Authentication Failed

* Double-check username and password
* Ensure basic auth is configured on the Push Gateway side
* Check for special characters that may need escaping
