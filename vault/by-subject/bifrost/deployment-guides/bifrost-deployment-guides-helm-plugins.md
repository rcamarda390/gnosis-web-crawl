---
title: "Plugins"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins."
relates_to: ["bifrost-deployment-guides-helm-plugins-2"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins.

> Configure Bifrost plugins in Helm - telemetry, logging, semantic cache, OpenTelemetry, Datadog, governance, and custom plugins

Plugins are configured under `bifrost.plugins`. Each plugin is independently enabled/disabled. Pre-hooks run in registration order; post-hooks run in reverse order.

<Note>
  **Telemetry, logging, and governance are auto-loaded built-ins** - they are always active and do not need to be explicitly enabled. Their configuration lives in `bifrost.client.*` and `bifrost.governance.*`, not in the `plugins` block.

  The `plugins` block controls the opt-in plugins: `semanticCache`, `otel`, `datadog`, `maxim`, and custom plugins.
</Note>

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

***

<Tabs>
  <Tab title="Telemetry">
    ### Telemetry (Prometheus)

    <Note>
      Telemetry is **always active** - it cannot be disabled. You do not need to set `bifrost.plugins.telemetry.enabled`.
    </Note>

    Exposes Prometheus metrics at `GET /metrics`. Custom labels are set via `bifrost.client.prometheusLabels`:

    ```yaml theme={null}
    bifrost:
      client:
        prometheusLabels:
          - "environment=production"
          - "region=us-east-1"
    ```

    ```bash theme={null}
    # Verify metrics are exposed
    kubectl port-forward svc/bifrost 8080:8080 &
    curl http://localhost:8080/metrics | head -30
    ```

    **With Prometheus Push Gateway** (recommended for multi-replica / HA setups where pull-based scraping can miss pods):

## Plugins (continued 1)

    ```yaml theme={null}
    bifrost:
      plugins:
        telemetry:
          enabled: true
          config:
            push_gateway:
              enabled: true
              push_gateway_url: "http://prometheus-pushgateway.monitoring.svc.cluster.local:9091"
              job_name: "bifrost"
              instance_id: ""      # auto-derived from pod name if empty
              push_interval: 15
              basic_auth:
                username: ""
                password: ""
    ```

    **ServiceMonitor for Prometheus Operator:**

    ```yaml theme={null}
    serviceMonitor:
      enabled: true
      interval: 30s
      scrapeTimeout: 10s
      namespace: monitoring     # namespace where Prometheus is deployed
    ```
  </Tab>

  <Tab title="Logging">
    ### Request/Response Logging

    <Note>
      Logging is **auto-loaded** when `bifrost.client.enableLogging: true` and a log store is configured. You do not need to set `bifrost.plugins.logging.enabled`.
    </Note>

    Configure logging via the `client` block:

    | Parameter | Description | Default |
    | - | - | - |
    | `bifrost.client.enableLogging` | Enable request/response logging | `true` |
    | `bifrost.client.disableContentLogging` | Strip message body from logs (HIPAA/PCI) | `false` |
    | `bifrost.client.loggingHeaders` | HTTP headers to capture in log metadata | `[]` |

    ```yaml theme={null}
    bifrost:
      client:
        enableLogging: true
        disableContentLogging: false   # set true for HIPAA/compliance
        loggingHeaders:
          - "x-request-id"
          - "x-user-id"
          - "x-team-id"
    ```

    ```bash theme={null}
    # Verify logs are being written
    kubectl port-forward svc/bifrost 8080:8080 &
    curl -s "http://localhost:8080/api/logs?limit=5" | jq .
    ```

    See [Client Configuration](/deployment-guides/helm/client) for the full reference.
  </Tab>

  <Tab title="Governance">
    ### Governance
