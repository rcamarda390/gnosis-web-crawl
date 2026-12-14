---
title: "Telemetry: Monitoring Examples"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Telemetry: Monitoring Examples."
relates_to:
  - by-subject/bifrost/features/bifrost-features-telemetry.md
  - by-subject/bifrost/features/bifrost-features-telemetry-3.md
  - by-subject/bifrost/features/bifrost-features-telemetry-5.md
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Telemetry: Monitoring Examples.

## Monitoring Examples

### Success Rate Monitoring

Track the success rate of requests to different providers:

```promql theme={null}
# Success rate by provider
rate(bifrost_success_requests_total[5m]) /
rate(bifrost_upstream_requests_total[5m]) * 100
```

### Token Usage Analysis

Monitor token consumption across different models:

```promql theme={null}
# Input tokens per minute by model
increase(bifrost_input_tokens_total[1m])

# Output tokens per minute by model
increase(bifrost_output_tokens_total[1m])

# Token efficiency (output/input ratio)
rate(bifrost_output_tokens_total[5m]) /
rate(bifrost_input_tokens_total[5m])
```

### Cost Tracking

Monitor spending across providers and models:

```promql theme={null}
# Cost per second by provider
sum by (provider) (rate(bifrost_cost_total[1m]))

# Daily cost estimate
sum by (provider) (increase(bifrost_cost_total[1d]))

# Cost per request by provider and model
sum by (provider, model) (rate(bifrost_cost_total[5m])) /
sum by (provider, model) (rate(bifrost_upstream_requests_total[5m]))
```

### Cache Performance

Track cache effectiveness:

```promql theme={null}
# Cache hit rate by type
rate(bifrost_cache_hits_total[5m]) /
rate(bifrost_upstream_requests_total[5m]) * 100

# Direct vs semantic cache hits
sum by (cache_type) (rate(bifrost_cache_hits_total[5m]))
```

### Error Rate Analysis

Monitor error patterns:

```promql theme={null}
# Error rate by provider
rate(bifrost_error_requests_total[5m]) /
rate(bifrost_upstream_requests_total[5m]) * 100

# Errors by model
sum by (model) (rate(bifrost_error_requests_total[5m]))
```

## Configuration

Configure custom Prometheus labels to add dimensions for filtering and analysis:

> [tab] Web UI
>
> Prometheus Labels
>
> 1. Navigate to Configuration
>    * Open Bifrost UI at http://localhost:8080
>    * Go to Config tab
> 2. Prometheus Labels
>    ```
>    Custom Labels: team, environment, organization, project
>    ```

> [tab] API
>
> ```bash theme={null}
> # Update prometheus labels via API
> curl -X PATCH http://localhost:8080/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client": {
>       "prometheus_labels": ["team", "environment", "organization", "project"]
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "prometheus_labels": ["team", "environment", "organization", "project"],
>     "drop_excess_requests": false,
>     "initial_pool_size": 300
>   }
> }
> ```

### Dynamic Label Injection

Add custom label values at runtime using x-bf-dim-* headers:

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

Header Format:

* Prefix: x-bf-dim-
* Label name: Any string after the prefix, except reserved metric labels like path and method
* Value: String value for the label

These runtime dimensions are also forwarded to the other observability backends. The same x-bf-dim-* values appear in internal logs, OpenTelemetry span attributes, Datadog spans, and Maxim tags.

> [!NOTE]
>
> Legacy x-bf-prom-* headers still work for Prometheus-only behavior, but they are deprecated. When both prefixes provide the same label, x-bf-dim-* wins.
