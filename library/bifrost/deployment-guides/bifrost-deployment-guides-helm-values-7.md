---
title: "Values Reference: Common Patterns (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/values.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Values Reference: Common Patterns (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-6.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-8.md
---

# Values Reference

> Source: https://docs.getbifrost.ai/deployment-guides/helm/values.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Values Reference: Common Patterns (cont. 1).

## Common Patterns (cont. 1)

> [tab] Multi-Provider
>
> Multiple LLM providers with weighted load balancing.
>
> ```bash theme={null}
> kubectl create secret generic provider-keys \
>   --from-literal=openai-api-key='sk-...' \
>   --from-literal=anthropic-api-key='sk-ant-...' \
>   --from-literal=gemini-api-key='your-gemini-key'
> ```
>
> ```yaml theme={null}
> # multi-provider.yaml
> image:
>   tag: "v1.4.11"
>
> bifrost:
>   encryptionKey: "your-encryption-key"
>
>   client:
>     enableLogging: true
>
>   providers:
>     openai:
>       keys:
>         - name: "openai-primary"
>           value: "env.OPENAI_API_KEY"
>           weight: 2    # 50% of traffic
>     anthropic:
>       keys:
>         - name: "anthropic-primary"
>           value: "env.ANTHROPIC_API_KEY"
>           weight: 1    # 25%
>     gemini:
>       keys:
>         - name: "gemini-primary"
>           value: "env.GEMINI_API_KEY"
>           weight: 1    # 25%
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
>     gemini:
>       existingSecret: "provider-keys"
>       key: "gemini-api-key"
>       envVar: "GEMINI_API_KEY"
>
>   plugins:
>     telemetry:
>       enabled: true
>     logging:
>       enabled: true
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f multi-provider.yaml
> ```

## Common Patterns (cont. 2)

> [tab] External Database
>
> Use an existing PostgreSQL instance - RDS, Cloud SQL, Azure Database, or self-managed.
>
> ```bash theme={null}
> kubectl create secret generic postgres-credentials \
>   --from-literal=password='your-external-postgres-password'
> ```
>
> ```yaml theme={null}
> # external-db.yaml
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
>     host: "your-rds-endpoint.us-east-1.rds.amazonaws.com"
>     port: 5432
>     user: "bifrost"
>     database: "bifrost"
>     sslMode: "require"
>     existingSecret: "postgres-credentials"
>     passwordKey: "password"
>
> bifrost:
>   encryptionKey: "your-encryption-key"
>
>   providers:
>     openai:
>       keys:
>         - name: "openai-primary"
>           value: "sk-..."
>           weight: 1
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f external-db.yaml
> ```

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
