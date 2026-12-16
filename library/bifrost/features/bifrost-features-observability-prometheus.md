---
title: "Prometheus"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prometheus."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-2.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prometheus.

> Monitor Bifrost metrics with Prometheus scraping or Push Gateway for multi-node deployments

## Overview

Bifrost exposes Prometheus metrics via two methods:

1. Pull-based (Scraping): Traditional /metrics endpoint that Prometheus can scrape
2. Push-based (Push Gateway): Push metrics to a Prometheus Push Gateway for cluster deployments

> [!NOTE]
>
> For multi-node deployments: Use the Push Gateway method to ensure accurate metric aggregation. Traditional scraping may miss nodes behind load balancers.

## Pull-based Scraping

Bifrost automatically exposes a /metrics endpoint when the telemetry plugin is enabled (enabled by default). No additional configuration is needed. Under a path prefix (server.base_path) a scraper that goes through the proxy targets /<prefix>/metrics, for example metrics_path: /bifrost/metrics; the dashboard's Prometheus connector shows the exact URL.

> [!NOTE]
>
> When Bifrost's authentication is enabled (auth_config.is_enabled = true), the /metrics endpoint requires credentials. You can authenticate the scraper with either the admin Basic auth credentials (admin_username / admin_password from your auth_config) or, on Enterprise, a Bifrost API key with the Metrics permission. Without valid credentials, Prometheus receives 401 Unauthorized responses and scraping silently fails.

## Prometheus Configuration

Add Bifrost to your Prometheus prometheus.yml:

```yaml theme={null}
scrape_configs:
  - job_name: 'bifrost'
    static_configs:
      - targets: ['bifrost-host:8080']
    scrape_interval: 15s
```

If Bifrost authentication is enabled, add basic_auth to your scrape config:

```yaml theme={null}
scrape_configs:
  - job_name: 'bifrost'
    static_configs:
      - targets: ['bifrost-host:8080']
    scrape_interval: 15s
    basic_auth:
      username: '<admin_username>'
      password: '<admin_password>'
```

> [!WARNING]
>
> Prometheus scrapes over plain http by default, which sends the Basic auth credentials or API key in cleartext. When Bifrost is served over TLS, set scheme: https (and any required tls_config) in the scrape config so credentials are not exposed in transit.

#### Authenticating with an API Key <sup>Enterprise</sup>

On Enterprise deployments, you can scrape /metrics with a Bifrost API key instead of the admin Basic auth credentials. Create an API key with the Metrics permission (included in all default roles) from Settings → API Keys (see [Creating API Keys](by-subject/bifrost/api/bifrost-api-procuring-api-keys.md)), then pass it as a bearer token in your scrape config:

```yaml theme={null}
scrape_configs:
  - job_name: 'bifrost'
    static_configs:
      - targets: ['bifrost-host:8080']
    scrape_interval: 15s
    authorization:
      type: Bearer
      credentials: '<bfst-your-api-key>'
```

Older Prometheus versions that lack the authorization block can use bearer_token instead:

```yaml theme={null}
    bearer_token: '<bfst-your-api-key>'
```

> [!NOTE]
>
> API-key auth for /metrics is an Enterprise feature. On the open-source build, the /metrics endpoint accepts only Basic auth (the admin_username / admin_password above).

## Endpoint

```
GET /metrics
```

Returns metrics in Prometheus exposition format.
