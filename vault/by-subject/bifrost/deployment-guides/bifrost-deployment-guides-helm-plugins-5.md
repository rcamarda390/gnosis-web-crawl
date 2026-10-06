---
title: "Plugins: Plugins (continued 8)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: Plugins (continued 8)."
relates_to: ["bifrost-deployment-guides-helm-plugins", "bifrost-deployment-guides-helm-plugins-4", "bifrost-deployment-guides-helm-plugins-6"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: Plugins (continued 8).

## Plugins (continued 8)

    ```yaml theme={null}
    # datadog-values.yaml
    image:
      tag: "v1.4.11"

    bifrost:
      plugins:
        datadog:
          enabled: true
          config:
            service_name: "bifrost"
            agent_host: "env.HOST_IP"        # node-local DaemonSet agent (APM traces)
            dogstatsd_host: "env.HOST_IP"    # node-local DaemonSet agent (metrics)
            # agent_port / dogstatsd_port default to 8126 / 8125 — set only for non-standard ports
            env: "production"
            version: "v1.4.11"
            enable_traces: true
            custom_tags:
              team: "platform"
              region: "us-east-1"

    # Inject HOST_IP so Bifrost can reach the DaemonSet agent on the same node
    env:
      - name: HOST_IP
        valueFrom:
          fieldRef:
            fieldPath: status.hostIP
    ```

    <Note>
      Use the `env.HOST_IP` reference (resolved by Bifrost), not `$(HOST_IP)`. Kubernetes only expands `$(VAR)` syntax in a container's `env`, `command`, and `args` — **not** inside a mounted ConfigMap file, which is where this config lands. Bifrost's own `env.` prefix resolves the variable at load time, so it works regardless of where the value is rendered.
    </Note>

    ```bash theme={null}
    helm upgrade bifrost bifrost/bifrost --reuse-values -f datadog-values.yaml
    ```
  </Tab>

  <Tab title="Maxim">
    ### Maxim Observability

    Sends LLM request/response data to [Maxim](https://getmaxim.ai) for tracing, evaluation, and observability.

## Plugins (continued 9)

    | Parameter | Description | Default |
    | - | - | - |
    | `bifrost.plugins.maxim.enabled` | Enable Maxim plugin | `false` |
    | `bifrost.plugins.maxim.config.api_key` | Maxim API key (plain text, prefer secret) | `""` |
    | `bifrost.plugins.maxim.config.log_repo_id` | Maxim log repository ID | `""` |
    | `bifrost.plugins.maxim.secretRef.name` | Kubernetes Secret name for API key | `""` |
    | `bifrost.plugins.maxim.secretRef.key` | Key within the secret | `"api-key"` |

    ```bash theme={null}
    kubectl create secret generic maxim-credentials \
      --from-literal=api-key='your-maxim-api-key'
    ```

    ```yaml theme={null}
    # maxim-values.yaml
    image:
      tag: "v1.4.11"

    bifrost:
      plugins:
        maxim:
          enabled: true
          config:
            log_repo_id: "your-log-repo-id"
          secretRef:
            name: "maxim-credentials"
            key: "api-key"
    ```

    ```bash theme={null}
    helm upgrade bifrost bifrost/bifrost --reuse-values -f maxim-values.yaml
    ```
  </Tab>

  <Tab title="Custom Plugin">
    ### Custom / Dynamic Plugins

    Load a custom Go plugin (compiled `.so` file) at runtime.

    | Parameter | Description | Default |
    | - | - | - |
    | `bifrost.plugins.custom[].name` | Unique plugin name | `""` |
    | `bifrost.plugins.custom[].enabled` | Enable custom plugin | `false` |
    | `bifrost.plugins.custom[].path` | Path to compiled `.so` file in the container | `""` |
    | `bifrost.plugins.custom[].config` | Arbitrary plugin-specific configuration | `{}` |

    ```yaml theme={null}
    bifrost:
      plugins:
        custom:
          - name: "my-custom-plugin"
            enabled: true
            path: "/plugins/my-plugin.so"
            config:
              api_endpoint: "https://my-service.example.com"
              timeout: 5000
    ```

    Mount the `.so` file via a volume:
