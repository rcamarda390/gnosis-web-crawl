---
title: "Cluster Mode & HA"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/cluster.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Cluster Mode & HA."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster-2.md
---

# Cluster Mode & HA

> Source: https://docs.getbifrost.ai/deployment-guides/helm/cluster.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cluster Mode & HA.

> Run Bifrost in a multi-replica cluster with gossip-based peer discovery, distributed state sync, and high-availability configuration

Cluster mode enables multiple Bifrost replicas to share state - rate limits, budget counters, and governance data - across pods. When bifrost.cluster.enabled is false (the default), each replica operates independently and state is only shared via the database.

> [!NOTE]
>
> Cluster mode requires PostgreSQL as the storage backend. SQLite is single-node only.

> [!WARNING]
>
> bifrost.cluster.* is an enterprise capability. OSS images accept these values but do not run cluster mode at runtime.

## When to Use Cluster Mode

| Scenario | Recommendation |
| - | - |
| Single replica | Not needed |
| Multiple replicas, shared DB only | Enable cluster mode - the database is not polled for changes after startup, so config, virtual keys, routing rules, and RBAC written on one replica never reach the others without gossip/gRPC |
| Multiple replicas with strict per-minute rate limiting | Enable cluster mode - in-memory counters are synced via gossip |
| Geographic multi-region | Enable cluster mode with DNS or Consul discovery |
| Serverless platforms without peer-to-peer networking (e.g. Cloud Run) | Use broker mode instead of gossip - see note below |

> [!WARNING]
>
> A shared PostgreSQL database alone does not keep replicas in sync. Each replica loads config into memory once at startup and never re-reads the database afterward, so changes made through the API or UI on one replica are invisible to the others until cluster mode (or a restart) propagates them. This applies to any multi-replica deployment, not just ones with strict rate limiting.

> [!NOTE]
>
> The Helm chart deploys the default mesh clustering, which needs nodes to
> reach each other directly over gossip (10101) and gRPC (10102). On
> platforms that do not allow peer-to-peer connectivity - such as Google Cloud
> Run - use broker mode, where nodes only make an outbound connection to a
> central relay. See [Enterprise Clustering → Broker Mode](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md).

## Basic Cluster Setup

```yaml theme={null}
# cluster-values.yaml
image:
  tag: "v1.4.11"

replicaCount: 3

storage:
  mode: postgres

postgresql:
  external:
    enabled: true
    host: "your-postgres-host.example.com"
    port: 5432
    user: bifrost
    database: bifrost
    sslMode: require
    existingSecret: "postgres-credentials"
    passwordKey: "password"

bifrost:
  encryptionKeySecret:
    name: "bifrost-encryption"
    key: "encryption-key"

  cluster:
    enabled: true
    gossip:
      port: 10101
      config:
        timeoutSeconds: 10
        successThreshold: 3
        failureThreshold: 3
    grpc:
      port: 10102 # this is the default port if grpc is not mentioned, can be overridden

# Spread replicas across nodes for true HA
affinity:
  podAntiAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            app.kubernetes.io/name: bifrost
        topologyKey: kubernetes.io/hostname

# Conservative scale-down: avoid killing pods mid-stream
autoscaling:
  enabled: true
  minReplicas: 3
  maxReplicas: 10
  targetCPUUtilizationPercentage: 70
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
        - type: Pods
          value: 1
          periodSeconds: 120

# Give in-flight SSE streams time to drain
terminationGracePeriodSeconds: 90
lifecycle:
  preStop:
    exec:
      command: ["sh", "-c", "sleep 20"]
```

> [!NOTE]
>
> For version 1.4.x - you will need to expose 10102 TCP port and 10101 UDP port for cluster discovery.

```bash theme={null}
kubectl create secret generic postgres-credentials \
  --from-literal=password='your-postgres-password'

kubectl create secret generic bifrost-encryption \
  --from-literal=encryption-key='your-32-byte-encryption-key'

helm install bifrost bifrost/bifrost -f cluster-values.yaml
```
