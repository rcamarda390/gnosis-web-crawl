---
title: "Values Reference: Common Patterns (cont. 3)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/values.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Values Reference: Common Patterns (cont. 3)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-7.md
---

# Values Reference

> Source: https://docs.getbifrost.ai/deployment-guides/helm/values.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Values Reference: Common Patterns (cont. 3).

## Common Patterns (cont. 3)

> [tab] AI Workloads
>
> Semantic response caching for high-volume AI inference.
>
> ```bash theme={null}
> kubectl create secret generic bifrost-encryption \
>   --from-literal=key='your-32-byte-encryption-key'
>
> kubectl create secret generic provider-keys \
>   --from-literal=openai-api-key='sk-your-key'
> ```
>
> ```yaml theme={null}
> # ai-workload.yaml
> image:
>   tag: "v1.4.11"
>
> storage:
>   mode: postgres
>
> postgresql:
>   enabled: true
>   auth:
>     password: "secure-password"
>   primary:
>     persistence:
>       size: 50Gi
>
> vectorStore:
>   enabled: true
>   type: weaviate
>   weaviate:
>     enabled: true
>     persistence:
>       size: 50Gi
>
> bifrost:
>   encryptionKeySecret:
>     name: "bifrost-encryption"
>     key: "key"
>
>   providers:
>     openai:
>       keys:
>         - name: "openai-primary"
>           value: "env.OPENAI_API_KEY"
>           weight: 1
>
>   providerSecrets:
>     openai:
>       existingSecret: "provider-keys"
>       key: "openai-api-key"
>       envVar: "OPENAI_API_KEY"
>
>   plugins:
>     semanticCache:
>       enabled: true
>       config:
>         provider: "openai"
>         keys:
>           - value: "env.OPENAI_API_KEY"
>             weight: 1
>         embedding_model: "text-embedding-3-small"
>         dimension: 1536
>         threshold: 0.85
>         ttl: "1h"
>         cache_by_model: true
>         cache_by_provider: true
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f ai-workload.yaml
> ```

## Common Patterns (cont. 4)

> [tab] Kubernetes Secrets Only
>
> Zero credentials in values files - all sensitive data in Kubernetes Secrets.
>
> ```bash theme={null}
> kubectl create secret generic postgres-credentials \
>   --from-literal=password='your-postgres-password'
>
> kubectl create secret generic bifrost-encryption \
>   --from-literal=key='your-encryption-key'
>
> kubectl create secret generic provider-keys \
>   --from-literal=openai-api-key='sk-...' \
>   --from-literal=anthropic-api-key='sk-ant-...'
>
> kubectl create secret generic qdrant-credentials \
>   --from-literal=api-key='your-qdrant-api-key'
> ```
>
> ```yaml theme={null}
> # secrets-only.yaml
> image:
>   tag: "v1.4.11"
>
> storage:
>   mode: postgres
>
> postgresql:
>   enabled: false
>   external:
>     enabled: true
>     host: "postgres.example.com"
>     port: 5432
>     user: "bifrost"
>     database: "bifrost"
>     sslMode: "require"
>     existingSecret: "postgres-credentials"
>     passwordKey: "password"
>
> vectorStore:
>   enabled: true
>   type: qdrant
>   qdrant:
>     enabled: false
>     external:
>       enabled: true
>       host: "qdrant.example.com"
>       port: 6334
>       existingSecret: "qdrant-credentials"
>       apiKeyKey: "api-key"
>
> bifrost:
>   encryptionKeySecret:
>     name: "bifrost-encryption"
>     key: "key"
>
>   providers:
>     openai:
>       keys:
>         - name: "openai-primary"
>           value: "env.OPENAI_API_KEY"
>           weight: 1
>     anthropic:
>       keys:
>         - name: "anthropic-primary"
>           value: "env.ANTHROPIC_API_KEY"
>           weight: 1
>
>   providerSecrets:
>     openai:
>       existingSecret: "provider-keys"
>       key: "openai-api-key"
>       envVar: "OPENAI_API_KEY"
>     anthropic:
>       existingSecret: "provider-keys"
>       key: "anthropic-api-key"
>       envVar: "ANTHROPIC_API_KEY"
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f secrets-only.yaml
> ```

## Agent Gateway

Use bifrost.client.a2aPrivateAllowlist for private network destinations and bifrost.agents[].credential_origins for additional runtime origins. These are separate permissions. See [Agent Gateway destination permissions](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client.md) for a complete values example and the corresponding config.json fields.
