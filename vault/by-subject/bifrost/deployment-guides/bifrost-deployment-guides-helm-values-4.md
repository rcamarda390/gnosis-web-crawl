---
title: "Values Reference: Common Patterns"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/values.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Values Reference: Common Patterns."
relates_to: ["bifrost-deployment-guides-helm-values", "bifrost-deployment-guides-helm-values-3", "bifrost-deployment-guides-helm-values-5"]
---

# Values Reference

> Source: https://docs.getbifrost.ai/deployment-guides/helm/values.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Values Reference: Common Patterns.

## Common Patterns

Ready-made values files for the most common deployment scenarios. Each pattern builds on the [quickstart](/deployment-guides/helm).

<Tabs>
  <Tab title="Development">
    Simple setup for local testing. SQLite, single replica, no autoscaling.

    ```bash theme={null}
    helm install bifrost bifrost/bifrost \
      --set image.tag=v1.4.11 \
      --set 'bifrost.providers.openai.keys[0].name=dev-key' \
      --set 'bifrost.providers.openai.keys[0].value=sk-your-key' \
      --set 'bifrost.providers.openai.keys[0].weight=1'
    ```

    ```bash theme={null}
    # Access
    kubectl port-forward svc/bifrost 8080:8080
    ```
  </Tab>

  <Tab title="Multi-Provider">
    Multiple LLM providers with weighted load balancing.

    ```bash theme={null}
    kubectl create secret generic provider-keys \
      --from-literal=openai-api-key='sk-...' \
      --from-literal=anthropic-api-key='sk-ant-...' \
      --from-literal=gemini-api-key='your-gemini-key'
    ```

## Common Patterns (cont. 1)

    ```yaml theme={null}
    # multi-provider.yaml
    image:
      tag: "v1.4.11"

    bifrost:
      encryptionKey: "your-encryption-key"

      client:
        enableLogging: true

      providers:
        openai:
          keys:
            - name: "openai-primary"
              value: "env.OPENAI_API_KEY"
              weight: 2    # 50% of traffic
        anthropic:
          keys:
            - name: "anthropic-primary"
              value: "env.ANTHROPIC_API_KEY"
              weight: 1    # 25%
        gemini:
          keys:
            - name: "gemini-primary"
              value: "env.GEMINI_API_KEY"
              weight: 1    # 25%

      providerSecrets:
        openai:
          existingSecret: "provider-keys"
          key: "openai-api-key"
          envVar: "OPENAI_API_KEY"
        anthropic:
          existingSecret: "provider-keys"
          key: "anthropic-api-key"
          envVar: "ANTHROPIC_API_KEY"
        gemini:
          existingSecret: "provider-keys"
          key: "gemini-api-key"
          envVar: "GEMINI_API_KEY"

      plugins:
        telemetry:
          enabled: true
        logging:
          enabled: true
    ```

    ```bash theme={null}
    helm install bifrost bifrost/bifrost -f multi-provider.yaml
    ```
  </Tab>

  <Tab title="External Database">
    Use an existing PostgreSQL instance - RDS, Cloud SQL, Azure Database, or self-managed.

    ```bash theme={null}
    kubectl create secret generic postgres-credentials \
      --from-literal=password='your-external-postgres-password'
    ```

## Common Patterns (cont. 2)

    ```yaml theme={null}
    # external-db.yaml
    image:
      tag: "v1.4.11"

    storage:
      mode: postgres

    postgresql:
      enabled: false
      external:
        enabled: true
        host: "your-rds-endpoint.us-east-1.rds.amazonaws.com"
        port: 5432
        user: "bifrost"
        database: "bifrost"
        sslMode: "require"
        existingSecret: "postgres-credentials"
        passwordKey: "password"

    bifrost:
      encryptionKey: "your-encryption-key"

      providers:
        openai:
          keys:
            - name: "openai-primary"
              value: "sk-..."
              weight: 1
    ```

    ```bash theme={null}
    helm install bifrost bifrost/bifrost -f external-db.yaml
    ```
  </Tab>

  <Tab title="AI Workloads">
    Semantic response caching for high-volume AI inference.

    ```bash theme={null}
    kubectl create secret generic bifrost-encryption \
      --from-literal=key='your-32-byte-encryption-key'

    kubectl create secret generic provider-keys \
      --from-literal=openai-api-key='sk-your-key'
    ```
