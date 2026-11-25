---
title: "Quick Start: Quick Start (continued 7)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Quick Start: Quick Start (continued 7)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-5.md
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start: Quick Start (continued 7).

## Quick Start (continued 7)

>     - host: bifrost.yourcompany.com
>       paths:
>         - path: /
>           pathType: Prefix
>   tls:
>     - secretName: bifrost-tls
>       hosts:
>         - bifrost.yourcompany.com
>
> bifrost:
>   encryptionKeySecret:
>     name: "bifrost-encryption"
>     key: "key"
>
>   client:
>     initialPoolSize: 1000
>     dropExcessRequests: true
>     enableLogging: true
>     disableContentLogging: false    # set true for HIPAA/compliance
>     logRetentionDays: 365
>     enforceGovernanceHeader: true
>     maxRequestBodySizeMb: 100
>     allowedOrigins:
>       - "https://yourcompany.com"
>       - "https://*.yourcompany.com"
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
>
>   governance:
>     authConfig:
>       isEnabled: true
>       disableAuthOnInference: false
>       existingSecret: "bifrost-admin-credentials"
>       usernameKey: "username"
>       passwordKey: "password"
>
>   plugins:
>     telemetry:
>       enabled: true
>       version: 1
>     logging:
>       enabled: true
>       version: 1
>     governance:
>       enabled: true
>       version: 1
>       config:
>         is_vk_mandatory: true
>     semanticCache:
>       enabled: true
>       version: 1
>       config:
>         provider: "openai"
>         embedding_model: "text-embedding-3-small"
>         dimension: 1536
>         threshold: 0.85
>         ttl: "1h"
>
> affinity:
>   podAntiAffinity:
>     requiredDuringSchedulingIgnoredDuringExecution:
>       - labelSelector:

## Quick Start (continued 8)

>           matchLabels:
>             app.kubernetes.io/name: bifrost
>         topologyKey: kubernetes.io/hostname
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f enterprise.yaml
> ```
>
> Next steps: jump to Next Steps.
>
> ## Enterprise Support
>
> Enterprise customers have access to:
>
> * Dedicated Slack channel for support
> * Priority bug fixes and feature requests
> * Custom feature development
> * SLA guarantees
> * Compliance documentation (SOC2, HIPAA, etc.)
>
> Contact [support@getmaxim.ai](mailto:support@getmaxim.ai) for support.

## Operations

### Upgrade

```bash theme={null}
helm repo update

# Upgrade reusing all existing values
helm upgrade bifrost bifrost/bifrost --reuse-values

# Upgrade with new values
helm upgrade bifrost bifrost/bifrost -f your-values.yaml

# Upgrade and override a single field
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set image.tag=v1.4.11
```

### Rollback

```bash theme={null}
helm history bifrost
helm rollback bifrost          # to previous revision
helm rollback bifrost 2        # to specific revision
```

### Scale

```bash theme={null}
kubectl scale deployment bifrost --replicas=5

# Or via Helm
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set replicaCount=5
```

### Uninstall

```bash theme={null}
helm uninstall bifrost

# Also remove PVCs (permanently deletes all data)
kubectl delete pvc -l app.kubernetes.io/instance=bifrost
```
