---
title: "Values Reference: Values Examples"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/values.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Values Reference: Values Examples."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-6.md
---

# Values Reference

> Source: https://docs.getbifrost.ai/deployment-guides/helm/values.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Values Reference: Values Examples.

## Values Examples

The chart ships ready-made example files under [helm-charts/bifrost/values-examples/](https://github.com/maximhq/bifrost/tree/main/helm-charts/bifrost/values-examples):

| File | Use case |
| - | - |
| sqlite-only.yaml | Minimal local/dev setup |
| postgres-only.yaml | Single-store Postgres |
| production-ha.yaml | HA: 3 replicas, Postgres, Weaviate, HPA, Ingress |
| providers-and-virtual-keys.yaml | All 23 providers + 7 virtual key patterns |
| secrets-from-k8s.yaml | All sensitive values from Kubernetes Secrets |
| external-postgres.yaml | Point at an existing Postgres instance |
| postgres-redis.yaml | Postgres + Redis vector store |
| postgres-weaviate.yaml | Postgres + Weaviate vector store |
| postgres-qdrant.yaml | Postgres + Qdrant vector store |
| semantic-cache-secret-example.yaml | Semantic cache with secret injection |
| mixed-backend.yaml | Config store = postgres, logs store = sqlite |

Install from an example file directly:

```bash theme={null}
helm install bifrost bifrost/bifrost \
  -f https://raw.githubusercontent.com/maximhq/bifrost/main/helm-charts/bifrost/values-examples/production-ha.yaml \
  --set image.tag=v1.4.11
```

## Helm Operations

### View current values

```bash theme={null}
helm get values bifrost
```

### Diff before upgrading (requires helm-diff plugin)

```bash theme={null}
helm diff upgrade bifrost bifrost/bifrost -f my-values.yaml
```

### Rollback

```bash theme={null}
helm history bifrost
helm rollback bifrost       # to previous revision
helm rollback bifrost 2     # to revision 2
```

### Uninstall

```bash theme={null}
helm uninstall bifrost

# Also remove PVCs (deletes all data)
kubectl delete pvc -l app.kubernetes.io/instance=bifrost
```

## All Key Parameters

A quick-reference table of the most commonly used top-level parameters:

| Parameter | Description | Default |
| - | - | - |
| image.tag | Required. Bifrost image version (e.g., v1.4.11) | "" |
| replicaCount | Number of replicas | 1 |
| storage.mode | Storage backend (sqlite or postgres) | sqlite |
| storage.persistence.size | PVC size for SQLite | 10Gi |
| postgresql.enabled | Deploy embedded PostgreSQL | false |
| vectorStore.enabled | Enable vector store | false |
| vectorStore.type | Vector store type (weaviate, redis, qdrant, pinecone, chromem, pgvector) | none |
| bifrost.encryptionKey | Optional encryption key (use encryptionKeySecret in production). If omitted, data is stored in plaintext. | "" |
| bifrost.loadBalancer.enabled | Render load_balancer_config from the bifrost.loadBalancer.* keys *(enterprise only)*. See [Adaptive Routing settings](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md) | false |
| bifrost.circuitBreakerConfig | Circuit breaker policies, rendered as circuit_breaker_config *(enterprise only)*. See [Circuit Breaker](by-subject/bifrost/enterprise/bifrost-enterprise-circuit-breaker.md) | unset |
| ingress.enabled | Enable ingress | false |
| autoscaling.enabled | Enable HPA | false |
