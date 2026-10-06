---
title: "Plugins: Plugins (continued 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: Plugins (continued 6)."
relates_to: ["bifrost-deployment-guides-helm-plugins", "bifrost-deployment-guides-helm-plugins-3", "bifrost-deployment-guides-helm-plugins-5"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: Plugins (continued 6).

## Plugins (continued 6)

    ```yaml theme={null}
    # otel-values.yaml
    image:
      tag: "v1.4.11"

    bifrost:
      plugins:
        otel:
          enabled: true
          config:
            service_name: "bifrost-production"
            collector_url: "otel-collector.observability.svc.cluster.local:4317"
            trace_type: "genai_extension"
            protocol: "grpc"
            insecure: true        # set false in production with a proper cert
            metrics_enabled: true
            metrics_endpoint: "otel-collector.observability.svc.cluster.local:4317"
            metrics_push_interval: 15
            headers:
              x-honeycomb-team: "env.HONEYCOMB_API_KEY"
    ```

    ```bash theme={null}
    helm upgrade bifrost bifrost/bifrost --reuse-values -f otel-values.yaml
    ```

    **With authentication headers from a Kubernetes Secret:**

    ```bash theme={null}
    kubectl create secret generic otel-credentials \
      --from-literal=api-key='your-honeycomb-or-grafana-key'
    ```

    ```yaml theme={null}
    bifrost:
      plugins:
        otel:
          enabled: true
          config:
            collector_url: "api.honeycomb.io:443"
            protocol: "grpc"
            headers:
              x-honeycomb-team: "env.OTEL_API_KEY"

      providerSecrets:
        otel-key:
          existingSecret: "otel-credentials"
          key: "api-key"
          envVar: "OTEL_API_KEY"
    ```
  </Tab>

  <Tab title="Datadog">
    ### Datadog APM

    Sends traces to a Datadog Agent running in the cluster.

## Plugins (continued 7)

    | Parameter | Description | Default |
    | - | - | - |
    | `bifrost.plugins.datadog.enabled` | Enable Datadog tracing | `false` |
    | `bifrost.plugins.datadog.config.service_name` | Service name | `"bifrost"` |
    | `bifrost.plugins.datadog.config.agent_addr` | Datadog Agent address as combined `host:port`. Overridden by `agent_host` | `"localhost:8126"` |
    | `bifrost.plugins.datadog.config.agent_host` | Datadog Agent host, set separately from the port. Supports `env.VAR_NAME`. Takes precedence over `agent_addr` | `""` |
    | `bifrost.plugins.datadog.config.agent_port` | Datadog Agent port, used with `agent_host` | `"8126"` |
    | `bifrost.plugins.datadog.config.dogstatsd_addr` | DogStatsD address as combined `host:port`. Overridden by `dogstatsd_host` | `"localhost:8125"` |
    | `bifrost.plugins.datadog.config.dogstatsd_host` | DogStatsD host, set separately from the port. Supports `env.VAR_NAME`. Takes precedence over `dogstatsd_addr` | `""` |
    | `bifrost.plugins.datadog.config.dogstatsd_port` | DogStatsD port, used with `dogstatsd_host` | `"8125"` |
    | `bifrost.plugins.datadog.config.env` | Deployment environment tag | `""` |
    | `bifrost.plugins.datadog.config.version` | Version tag | `""` |
    | `bifrost.plugins.datadog.config.enable_traces` | Enable trace collection | `true` |
    | `bifrost.plugins.datadog.config.custom_tags` | Extra tags on all spans | `{}` |

    The Datadog Agent is typically deployed via the [Datadog Helm chart](https://docs.datadoghq.com/containers/kubernetes/installation/) as a DaemonSet, making it available at the node's hostIP.

    Inject the node IP via the downward API and reference it with `agent_host` / `dogstatsd_host`. The host comes from the cluster (the node IP) and the port is fixed, so the two can't be collapsed into one variable — use the separate host/port fields rather than `agent_addr`.
