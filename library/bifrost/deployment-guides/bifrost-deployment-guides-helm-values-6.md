---
title: "Values Reference: Secret Reference Parameters"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/values.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Values Reference: Secret Reference Parameters."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-7.md
---

# Values Reference

> Source: https://docs.getbifrost.ai/deployment-guides/helm/values.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Values Reference: Secret Reference Parameters.

## Secret Reference Parameters

Use existing Kubernetes Secrets instead of plain-text values. Every sensitive field in the chart has a corresponding existingSecret / secretRef alternative:

| Parameter | Description | Default |
| - | - | - |
| bifrost.encryptionKeySecret.name | Secret name for encryption key | "" |
| bifrost.encryptionKeySecret.key | Key within the secret | "encryption-key" |
| postgresql.external.existingSecret | Secret name for PostgreSQL password | "" |
| postgresql.external.passwordKey | Key within the secret | "password" |
| vectorStore.redis.external.existingSecret | Secret name for Redis password | "" |
| vectorStore.redis.external.passwordKey | Key within the secret | "password" |
| vectorStore.weaviate.external.existingSecret | Secret name for Weaviate API key | "" |
| vectorStore.weaviate.external.apiKeyKey | Key within the secret | "api-key" |
| vectorStore.qdrant.external.existingSecret | Secret name for Qdrant API key | "" |
| vectorStore.qdrant.external.apiKeyKey | Key within the secret | "api-key" |
| bifrost.plugins.maxim.secretRef.name | Secret name for Maxim API key | "" |
| bifrost.plugins.maxim.secretRef.key | Key within the secret | "api-key" |
| bifrost.providerSecrets.<provider>.existingSecret | Secret name for provider API key | "" |
| bifrost.providerSecrets.<provider>.key | Key within the secret | "api-key" |
| bifrost.providerSecrets.<provider>.envVar | Environment variable name to inject | "" |

## Advanced Configuration

### Comprehensive Example

A production-ready values file combining the most common settings:

```yaml theme={null}
# my-values.yaml
image:
  tag: "v1.4.11"

replicaCount: 3

storage:
  mode: postgres

postgresql:
  enabled: true
  auth:
    password: "secure-password"   # use existingSecret in production

autoscaling:
  enabled: true
  minReplicas: 3
  maxReplicas: 10

ingress:
  enabled: true
  className: nginx
  hosts:
    - host: bifrost.example.com
      paths:
        - path: /
          pathType: Prefix

bifrost:
  encryptionKeySecret:
    name: "bifrost-encryption"
    key: "key"
  providers:
    openai:
      keys:
        - name: "primary"
          value: "env.OPENAI_API_KEY"
          weight: 1
  providerSecrets:
    openai:
      existingSecret: "provider-api-keys"
      key: "openai-api-key"
      envVar: "OPENAI_API_KEY"
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f my-values.yaml
```

### Node Affinity & Scheduling

Deploy to specific nodes and spread replicas across hosts:

```yaml theme={null}
nodeSelector:
  node-type: ai-workload

affinity:
  podAntiAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            app.kubernetes.io/name: bifrost
        topologyKey: kubernetes.io/hostname

tolerations:
  - key: "gpu"
    operator: "Equal"
    value: "true"
    effect: "NoSchedule"
```

### Deployment & Pod Annotations

Useful for tooling like [Keel](https://keel.sh) for automatic image updates or Datadog APM injection:

```yaml theme={null}
deploymentAnnotations:
  keel.sh/policy: force
  keel.sh/trigger: poll

podAnnotations:
  ad.datadoghq.com/bifrost.logs: '[{"source":"bifrost","service":"bifrost"}]'
```

## Common Patterns

Ready-made values files for the most common deployment scenarios. Each pattern builds on the [quickstart](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md).

> [tab] Development
>
> Simple setup for local testing. SQLite, single replica, no autoscaling.
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost \
>   --set image.tag=v1.4.11 \
>   --set 'bifrost.providers.openai.keys[0].name=dev-key' \
>   --set 'bifrost.providers.openai.keys[0].value=sk-your-key' \
>   --set 'bifrost.providers.openai.keys[0].weight=1'
> ```
>
> ```bash theme={null}
> # Access
> kubectl port-forward svc/bifrost 8080:8080
> ```
