---
title: "Telemetry: Development & Testing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Telemetry: Development & Testing."
relates_to:
  - by-subject/bifrost/features/bifrost-features-telemetry.md
  - by-subject/bifrost/features/bifrost-features-telemetry-4.md
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Telemetry: Development & Testing.

## Development & Testing

For local development and testing, use the provided Docker Compose setup:

```bash theme={null}
# Navigate to telemetry plugin directory
cd plugins/telemetry

# Start Prometheus and Grafana
docker-compose up -d

# Access endpoints
# Prometheus: http://localhost:9090
# Grafana: http://localhost:3000 (admin/admin)
# Bifrost metrics: http://localhost:8080/metrics  (http://localhost:8080/<prefix>/metrics under server.base_path)
```

> [!WARNING]
>
> Development Only: The provided Docker Compose setup is for testing
> purposes only. Do not use in production without proper security, scaling, and
> persistence configuration.

You can use the Prometheus scraping endpoint to create your own Grafana dashboards. Given below are few examples created using the Docker Compose setup.

Grafana Dashboard

## Production Deployment

For production environments:

1. Deploy Prometheus with proper persistence, retention, and security
2. Configure scraping to target your Bifrost instances at /metrics
3. Set up Grafana with authentication and dashboards
4. Configure alerts based on your SLA requirements

Prometheus Scrape Configuration:

```yaml theme={null}
scrape_configs:
  - job_name: "bifrost-gateway"
    static_configs:
      - targets: ["bifrost-instance-1:8080", "bifrost-instance-2:8080"]
    scrape_interval: 30s
    metrics_path: /metrics
    # If Bifrost auth is enabled, add:
    # basic_auth:
    #   username: '<admin_username>'
    #   password: '<admin_password>'
```

> [!NOTE]
>
> If you have Bifrost authentication enabled (auth_config), you must include
> basic_auth in the scrape config with your admin_username and
> admin_password. See the [Prometheus
> docs](https://docs.getbifrost.ai/features/observability/prometheus.md#pull-based-scraping) for details.

## Production Alerting Examples

Configure alerts for critical scenarios using the new metrics:

High Error Rate Alert:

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

High Cost Alert:

```yaml theme={null}
- alert: BifrostHighCosts
  expr: sum by (provider) (increase(bifrost_cost_total[1d])) > 100 # $100/day threshold
  for: 10m
  labels:
    severity: warning
  annotations:
    summary: 'Daily cost for provider {{ $labels.provider }} exceeds $100 ({{ $value | printf "%.2f" }})'
```

Cache Performance Alert:

```yaml theme={null}
- alert: BifrostLowCacheHitRate
  expr: sum by (provider) (rate(bifrost_cache_hits_total[15m])) / sum by (provider) (rate(bifrost_upstream_requests_total[15m])) < 0.1
  for: 5m
  labels:
    severity: info
  annotations:
    summary: "Cache hit rate for provider {{ $labels.provider }} below 10% ({{ $value | humanizePercentage }})"
```

## Next Steps

* [Prometheus Documentation](https://prometheus.io/docs/) - Official Prometheus guides
* [Grafana Setup](https://grafana.com/docs/) - Dashboard creation and management
* [Tracing](by-subject/bifrost/features/bifrost-features-observability-default.md) - Request/response logging for detailed analysis
