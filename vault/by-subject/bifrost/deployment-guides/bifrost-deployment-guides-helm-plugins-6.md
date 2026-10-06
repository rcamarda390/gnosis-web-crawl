---
title: "Plugins: Plugins (continued 10)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: Plugins (continued 10)."
relates_to: ["bifrost-deployment-guides-helm-plugins", "bifrost-deployment-guides-helm-plugins-5"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: Plugins (continued 10).

## Plugins (continued 10)

    ```yaml theme={null}
    volumes:
      - name: custom-plugins
        configMap:
          name: bifrost-custom-plugins

    volumeMounts:
      - name: custom-plugins
        mountPath: /plugins
    ```

    Or use an init container to download the plugin binary:

    ```yaml theme={null}
    initContainers:
      - name: download-plugin
        image: curlimages/curl:8.6.0
        command:
          - sh
          - -c
          - |
            curl -fsSL https://plugins.example.com/my-plugin.so \
              -o /plugins/my-plugin.so
        volumeMounts:
          - name: plugin-dir
            mountPath: /plugins

    volumes:
      - name: plugin-dir
        emptyDir: {}

    volumeMounts:
      - name: plugin-dir
        mountPath: /plugins
    ```

    ```bash theme={null}
    helm upgrade bifrost bifrost/bifrost --reuse-values -f custom-plugin-values.yaml
    ```
  </Tab>
</Tabs>

***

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

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
