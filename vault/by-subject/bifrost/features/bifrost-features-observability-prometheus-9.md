---
title: "Prometheus: Troubleshooting"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prometheus: Troubleshooting."
relates_to: ["bifrost-features-observability-prometheus", "bifrost-features-observability-prometheus-8"]
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prometheus: Troubleshooting.

## Troubleshooting

### Push Gateway Connection Failed

```
failed to push metrics to push gateway: connection refused
```

* Verify the Push Gateway URL is correct and reachable from Bifrost
* Check firewall rules between Bifrost and Push Gateway
* Ensure Push Gateway is running: `curl http://pushgateway:9091/metrics`

### Metrics Not Appearing

* Verify the telemetry plugin is enabled (required for metrics collection)
* Check Bifrost logs for push errors
* Verify Prometheus is scraping the Push Gateway with `honor_labels: true`

### Authentication Failed

* Double-check username and password
* Ensure basic auth is configured on the Push Gateway side
* Check for special characters that may need escaping

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
