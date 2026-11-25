---
title: "Prometheus: Key Rotation Events <sup>v1.5.0-prerelease4+</sup>"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prometheus: Key Rotation Events <sup>v1.5.0-prerelease4+</sup>."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-7.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-9.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prometheus: Key Rotation Events <sup>v1.5.0-prerelease4+</sup>.

## Key Rotation Events <sup>v1.5.0-prerelease4+</sup>

bifrost_key_rotation_events_total is incremented once per actual key rotation, i.e. when a per-key failure causes the next attempt to switch to a different key. Rotation-triggering failures are bound to the specific key/account rather than the request (see [how failures are classified](https://docs.getbifrost.ai/features/retries-and-fallbacks.md#how-failures-are-classified)):

* rate_limit: this key is rate-limited; another may have capacity.
* credential: bad / revoked key, or key lacks permission.
* quota: the account behind the key is out of credit or over a spend cap.
* model_access / model_gone: this key cannot reach the model, or the model was retired; another key may still serve it.
* region_blocked: the provider refuses the request's location. Gemini refuses a free-tier project where a billed project is served from the same address, and Bedrock checks the account's billing address as well as the caller's, so another key may serve. When the block is the gateway's own address (OpenAI checks only that), the walk ends with the provider's error after one refused call per key.

Permanent per-key failures rotate even at max_retries = 0, so the counter moves for them regardless of the retry budget. It is not incremented for:

* terminal failures (no key left to move to),
* same-key retries on transient 5xx / network errors,
* non-retryable request-bound 4xx.

Labels are attributed to the key that failed and triggered the rotation:

| Label | Values | Description |
| - | - | - |
| provider | e.g. openai | LLM provider |
| requested_model | e.g. gpt-4o | Model as requested (before any alias resolution) |
| key_id | UUID | The provider API key that failed and was rotated away from |
| key_name | string | Human-readable name of the provider API key |
| fail_reason | error type string | Reason the rotation fired: rate_limit_error, authentication_error, billing_error, model_access_error or model_retired_error |

## Key Rotation Events <sup>v1.5.0-prerelease4+</sup> (cont. 1)

To inspect every attempted key on a failed request (including terminal failures that did not rotate), read the attempt_trail field on the corresponding log entry instead.

Example queries:

```promql theme={null}
# Rate of key rotations per provider
sum by (provider) (
  rate(bifrost_key_rotation_events_total[5m])
)

# Which specific keys are hitting rate limits most often
topk(5, sum by (provider, key_name) (
  rate(bifrost_key_rotation_events_total[1h])
))
```

## Push Gateway Setup

If you don't have a Push Gateway running, deploy one:

### Docker

```bash theme={null}
docker run -d -p 9091:9091 prom/pushgateway
```

### Kubernetes (Helm)

```bash theme={null}
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm install pushgateway prometheus-community/prometheus-pushgateway
```

### Configure Prometheus to Scrape Push Gateway

Add to your prometheus.yml:

```yaml theme={null}
scrape_configs:
  - job_name: 'pushgateway'
    honor_labels: true
    static_configs:
      - targets: ['pushgateway:9091']
```

> [!NOTE]
>
> The honor_labels: true setting is important - it preserves the job and instance labels pushed by Bifrost instead of overwriting them with the Push Gateway's labels.

## Pull vs Push: When to Use Each

| Scenario | Recommended Method |
| - | - |
| Single Bifrost instance | Pull (scraping) |
| Multiple instances, direct access | Pull (scraping) |
| Multiple instances behind load balancer | Push (Push Gateway) |
| Kubernetes with service mesh | Pull or Push |
| Serverless / ephemeral instances | Push (Push Gateway) |

### Why Push for Clusters?

When multiple Bifrost instances run behind a load balancer:

1. Scraping randomness: Each scrape may hit different nodes, missing metrics from others
2. Instance tracking: Push Gateway properly tracks per-instance metrics via instance label
3. Aggregation: Downstream tools (Grafana, Datadog) can aggregate across all instances
