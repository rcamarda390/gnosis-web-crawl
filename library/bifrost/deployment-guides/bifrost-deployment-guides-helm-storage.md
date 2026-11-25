---
title: "Storage"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-2.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage.

> Configure Bifrost storage backends in Helm - SQLite, PostgreSQL (embedded and external), per-store overrides, and S3/GCS/Azure Blob object storage for logs

Bifrost persists two types of data - config (providers, virtual keys, governance rules) and logs (request/response records). Each has its own store, both defaulting to the top-level storage.mode.

| Parameter | Description | Default |
| - | - | - |
| storage.mode | Default backend for both stores (sqlite or postgres) | sqlite |
| storage.configStore.type | Override backend for the config store | "" (inherits storage.mode) |
| storage.logsStore.type | Override backend for the logs store | "" (inherits storage.mode) |
| storage.logsStore.hiddenRequestTypes | Request types hidden from dashboard and log API reads; logs are still stored. Rendered as client.hidden_request_types. Also editable in the UI under Logs Settings. See [Hiding request types from the dashboard](by-subject/bifrost/architecture/bifrost-architecture-framework-log-store.md). | [] |

> [!NOTE]
>
> ClickHouse is a logs-store-only backend. The config store supports only sqlite and postgres. To use ClickHouse for logs, set storage.logsStore.type: clickhouse and keep the config store on SQLite or PostgreSQL — see ClickHouse Logs Store below.

> [!NOTE]
>
> When any store uses SQLite the chart deploys a StatefulSet with a PVC. With PostgreSQL only (no SQLite) it deploys a Deployment. Mixing backends (e.g. config=postgres, logs=sqlite) still requires a StatefulSet.

## SQLite (Default)

Simplest setup - no external database required. Bifrost runs as a StatefulSet with a persistent volume for the SQLite files.

| Parameter | Description | Default |
| - | - | - |
| storage.persistence.enabled | Create a PVC for SQLite data | true |
| storage.persistence.size | PVC size | 10Gi |
| storage.persistence.accessMode | PVC access mode | ReadWriteOnce |
| storage.persistence.storageClass | Storage class (leave empty for cluster default) | "" |
| storage.persistence.existingClaim | Reuse an existing PVC | "" |

```yaml theme={null}
# sqlite-values.yaml
image:
  tag: "v1.4.11"

storage:
  mode: sqlite
  persistence:
    enabled: true
    size: 20Gi
    # storageClass: "gp3"   # uncomment to pin storage class

bifrost:
  encryptionKey: "your-32-byte-encryption-key-here"
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f sqlite-values.yaml
```

Reuse an existing PVC (e.g. after a StatefulSet migration):

```yaml theme={null}
storage:
  persistence:
    existingClaim: "bifrost-data"
```

> [!WARNING]
>
> Upgrading from SQLite to PostgreSQL requires a data migration - the two stores are not compatible. Plan accordingly before switching storage.mode on a running deployment.

### StatefulSet Migration (chart v2.0.0+)

Prior to v2.0.0, SQLite used a Deployment + manual PVC. v2.0.0 moved SQLite to a StatefulSet. If upgrading from an older chart:

```bash theme={null}
# 1. Scale down the old deployment
kubectl scale deployment bifrost --replicas=0

# 2. Note the existing PVC name
kubectl get pvc

# 3. Upgrade the chart, pointing at the existing claim
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set storage.persistence.existingClaim=<your-old-pvc-name> \
  --set image.tag=v1.4.11
```
