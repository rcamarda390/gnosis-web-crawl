---
title: "Telemetry: Dynamic Label Injection"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Telemetry: Dynamic Label Injection."
relates_to: ["bifrost-features-telemetry", "bifrost-features-telemetry-3", "bifrost-features-telemetry-5"]
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Telemetry: Dynamic Label Injection.

## Dynamic Label Injection

Add custom label values at runtime using `x-bf-dim-*` headers:

```bash theme={null}
# Add custom labels to specific requests
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-dim-team: engineering" \
  -H "x-bf-dim-environment: production" \
  -H "x-bf-dim-organization: my-org" \
  -H "x-bf-dim-project: my-project" \
  -d '{
    "model": "gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

**Header Format:**

* Prefix: `x-bf-dim-`
* Label name: Any string after the prefix, except reserved metric labels like `path` and `method`
* Value: String value for the label

These runtime dimensions are also forwarded to the other observability backends. The same `x-bf-dim-*` values appear in internal logs, OpenTelemetry span attributes, and Maxim tags.

<Note>
  Legacy `x-bf-prom-*` headers still work for Prometheus-only behavior, but they are deprecated. When both prefixes provide the same label, `x-bf-dim-*` wins.
</Note>

***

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
# Bifrost metrics: http://localhost:8080/metrics
```

<Warning>
  **Development Only**: The provided Docker Compose setup is for testing
  purposes only. Do not use in production without proper security, scaling, and
  persistence configuration.
</Warning>

You can use the Prometheus scraping endpoint to create your own Grafana dashboards. Given below are few examples created using the Docker Compose setup.

<img src="https://mintcdn.com/bifrost/pg2nvSfno0tQR_mg/media/ui-grafana-dashboard.png?fit=max&auto=format&n=pg2nvSfno0tQR_mg&q=85&s=d955f6ccf0bbf7e3edcb173abbff5051" alt="Grafana Dashboard" width="1942" height="2040" data-path="media/ui-grafana-dashboard.png" />

## Production Deployment

For production environments:

1. **Deploy Prometheus** with proper persistence, retention, and security
2. **Configure scraping** to target your Bifrost instances at `/metrics`
3. **Set up Grafana** with authentication and dashboards
4. **Configure alerts** based on your SLA requirements

**Prometheus Scrape Configuration:**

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

<Info>
  If you have Bifrost authentication enabled (`auth_config`), you must include
  `basic_auth` in the scrape config with your `admin_username` and
  `admin_password`. See the [Prometheus
  docs](/features/observability/prometheus#pull-based-scraping) for details.
</Info>
