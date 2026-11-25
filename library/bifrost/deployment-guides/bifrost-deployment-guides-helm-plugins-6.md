---
title: "Plugins: Plugins (continued 10)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Plugins (continued 10)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-5.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Plugins (continued 10).

## Plugins (continued 10)

> [tab] Maxim
>
> ### Maxim Observability
>
> Sends LLM request/response data to [Maxim](https://getmaxim.ai) for tracing, evaluation, and observability.
>
> | Parameter | Description | Default |
> | - | - | - |
> | bifrost.plugins.maxim.enabled | Enable Maxim plugin | false |
> | bifrost.plugins.maxim.config.api_key | Maxim API key (plain text, prefer secret) | "" |
> | bifrost.plugins.maxim.config.log_repo_id | Maxim log repository ID | "" |
> | bifrost.plugins.maxim.secretRef.name | Kubernetes Secret name for API key | "" |
> | bifrost.plugins.maxim.secretRef.key | Key within the secret | "api-key" |
>
> ```bash theme={null}
> kubectl create secret generic maxim-credentials \
>   --from-literal=api-key='your-maxim-api-key'
> ```
>
> ```yaml theme={null}
> # maxim-values.yaml
> image:
>   tag: "v1.4.11"
>
> bifrost:
>   plugins:
>     maxim:
>       enabled: true
>       config:
>         log_repo_id: "your-log-repo-id"
>       secretRef:
>         name: "maxim-credentials"
>         key: "api-key"
> ```
>
> ```bash theme={null}
> helm upgrade bifrost bifrost/bifrost --reuse-values -f maxim-values.yaml
> ```

## Plugins (continued 11)

> [tab] Custom Plugin
>
> ### Custom / Dynamic Plugins
>
> Load a custom Go plugin (compiled .so file) at runtime.
>
> | Parameter | Description | Default |
> | - | - | - |
> | bifrost.plugins.custom[].name | Unique plugin name | "" |
> | bifrost.plugins.custom[].enabled | Enable custom plugin | false |
> | bifrost.plugins.custom[].path | Path to compiled .so file in the container | "" |
> | bifrost.plugins.custom[].config | Arbitrary plugin-specific configuration | {} |
>
> ```yaml theme={null}
> bifrost:
>   plugins:
>     custom:
>       - name: "my-custom-plugin"
>         enabled: true
>         path: "/plugins/my-plugin.so"
>         config:
>           api_endpoint: "https://my-service.example.com"
>           timeout: 5000
> ```
>
> Mount the .so file via a volume:
>
> ```yaml theme={null}
> volumes:
>   - name: custom-plugins
>     configMap:
>       name: bifrost-custom-plugins
>
> volumeMounts:
>   - name: custom-plugins
>     mountPath: /plugins
> ```
>
> Or use an init container to download the plugin binary:
>
> ```yaml theme={null}
> initContainers:
>   - name: download-plugin
>     image: curlimages/curl:8.6.0
>     command:
>       - sh
>       - -c
>       - |
>         curl -fsSL https://plugins.example.com/my-plugin.so \
>           -o /plugins/my-plugin.so
>     volumeMounts:
>       - name: plugin-dir
>         mountPath: /plugins
>
> volumes:
>   - name: plugin-dir
>     emptyDir: {}
>
> volumeMounts:
>   - name: plugin-dir
>     mountPath: /plugins
> ```
>
> ```bash theme={null}
> helm upgrade bifrost bifrost/bifrost --reuse-values -f custom-plugin-values.yaml
> ```

## All Plugins Together

```yaml theme={null}
# all-plugins-values.yaml
image:
  tag: "v1.4.11"

bifrost:
  encryptionKeySecret:
    name: "bifrost-encryption"
    key: "encryption-key"

  plugins:
    telemetry:
      enabled: true
      config:
        custom_labels:
          - name: "environment"
            value: "production"

    logging:
      enabled: true
      config:
        disable_content_logging: false
        logging_headers:
          - "x-request-id"

    governance:
      enabled: true
      config:
        is_vk_mandatory: true

    semanticCache:
      enabled: true
      config:
        provider: "openai"
        keys:
          - value: "env.CACHE_OPENAI_KEY"
            weight: 1
        embedding_model: "text-embedding-3-small"
        dimension: 1536
        threshold: 0.85
        ttl: "1h"

    otel:
      enabled: true
      config:
        service_name: "bifrost"
        collector_url: "otel-collector.observability.svc.cluster.local:4317"
        protocol: "grpc"
        insecure: true
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f all-plugins-values.yaml
```
