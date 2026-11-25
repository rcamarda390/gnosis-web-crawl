---
title: "Plugins"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-2.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins.

> Configure Bifrost plugins in Helm - telemetry, logging, semantic cache, OpenTelemetry, Datadog, governance, and custom plugins

Plugins are configured under bifrost.plugins. Each plugin is independently enabled/disabled. Pre-hooks run in registration order; post-hooks run in reverse order.

> [!NOTE]
>
> Telemetry, logging, and governance are auto-loaded built-ins - they are always active and do not need to be explicitly enabled. Their configuration lives in bifrost.client.* and bifrost.governance.*, not in the plugins block.
>
> The plugins block controls the opt-in plugins: semanticCache, otel, datadog, maxim, and custom plugins.

```yaml theme={null}
bifrost:
  plugins:
    semanticCache:
      enabled: false
    otel:
      enabled: false
    datadog:
      enabled: false
```

```bash theme={null}
# Enable an opt-in plugin at install time
helm install bifrost bifrost/bifrost \
  --set image.tag=v1.4.11 \
  --set bifrost.plugins.otel.enabled=true

# Or upgrade to enable a plugin without touching other values
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set bifrost.plugins.semanticCache.enabled=true
```

## Plugins (continued 1)

> [tab] Telemetry
>
> ### Telemetry (Prometheus)
>
> > [!NOTE]
> >
> > Telemetry is always active - it cannot be disabled. You do not need to set bifrost.plugins.telemetry.enabled.
>
> Exposes Prometheus metrics at GET /metrics. Custom labels are set via bifrost.client.prometheusLabels:
>
> ```yaml theme={null}
> bifrost:
>   client:
>     prometheusLabels:
>       - "environment=production"
>       - "region=us-east-1"
> ```
>
> ```bash theme={null}
> # Verify metrics are exposed
> kubectl port-forward svc/bifrost 8080:8080 &
> curl http://localhost:8080/metrics | head -30
> ```
>
> With Prometheus Push Gateway (recommended for multi-replica / HA setups where pull-based scraping can miss pods):
>
> ```yaml theme={null}
> bifrost:
>   plugins:
>     telemetry:
>       enabled: true
>       config:
>         push_gateway:
>           enabled: true
>           push_gateway_url: "http://prometheus-pushgateway.monitoring.svc.cluster.local:9091"
>           job_name: "bifrost"
>           instance_id: ""      # auto-derived from pod name if empty
>           push_interval: 15
>           basic_auth:
>             username: ""
>             password: ""
> ```
>
> ServiceMonitor for Prometheus Operator:
>
> ```yaml theme={null}
> serviceMonitor:
>   enabled: true
>   additionalLabels:
>     release: kube-prometheus-stack   # must match your Prometheus serviceMonitorSelector
>   interval: 30s
>   scrapeTimeout: 10s
>   namespace: monitoring     # namespace where Prometheus is deployed
> ```
>
> With auth enabled, /metrics needs credentials, so also set serviceMonitor.basicAuth.enabled: true. Secret references resolve in the ServiceMonitor's namespace, so when namespace differs from the release namespace, point serviceMonitor.basicAuth.existingSecret (and usernameKey / passwordKey) at a Secret in that namespace; the render fails otherwise. See [Monitoring](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md) for the full auth setup.
