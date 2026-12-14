---
title: "Storage: Qdrant"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Storage: Qdrant."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-9.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Storage: Qdrant.

## Qdrant

```yaml theme={null}
vectorStore:
  enabled: true
  type: qdrant
  qdrant:
    enabled: true          # deploy embedded Qdrant
    persistence:
      size: 10Gi
```

External Qdrant:

```bash theme={null}
kubectl create secret generic qdrant-credentials \
  --from-literal=api-key='your-qdrant-api-key'
```

```yaml theme={null}
vectorStore:
  enabled: true
  type: qdrant
  qdrant:
    enabled: false
    external:
      enabled: true
      host: "qdrant.example.com"
      port: 6334
      useTls: true
      existingSecret: "qdrant-credentials"
      apiKeyKey: "api-key"
```

## Pinecone

Pinecone is external-only.

```bash theme={null}
kubectl create secret generic pinecone-credentials \
  --from-literal=api-key='your-pinecone-api-key'
```

```yaml theme={null}
vectorStore:
  enabled: true
  type: pinecone
  pinecone:
    external:
      enabled: true
      indexHost: "your-index.svc.us-east1-gcp.pinecone.io"
      existingSecret: "pinecone-credentials"
      apiKeyKey: "api-key"
```

## pgvector

pgvector keeps vectors in a PostgreSQL database with the pgvector extension, 0.8.0 or later, and opens its own connection pool. By default it connects to the chart's PostgreSQL, the database the config store uses: postgresql.external when it is enabled, otherwise the bundled one when storage.mode is postgres and postgresql.enabled is true. The chart refuses to render pgvector with neither.

The bundled PostgreSQL image, postgres:16-alpine, does not include pgvector. On a new install, switch it to the pgvector image:

```yaml theme={null}
storage:
  mode: postgres
postgresql:
  enabled: true
  image:
    repository: pgvector/pgvector
    tag: "0.8.0-pg16"
vectorStore:
  enabled: true
  type: pgvector
```

> [!WARNING]
>
> Do not switch the image of an existing bundled install with a plain helm upgrade. The pgvector image is Debian-based and sorts text differently from the alpine image, so every index has to be rebuilt first. Follow the [migration guide in the chart README](https://github.com/maximhq/bifrost/blob/main/helm-charts/bifrost/README.md#migration-guide-for-existing-bundled-postgresql), or use an external PostgreSQL.

External PostgreSQL (a separate database for vectors):

```bash theme={null}
kubectl create secret generic pgvector-credentials \
  --from-literal=password='your-password'
```

```yaml theme={null}
vectorStore:
  enabled: true
  type: pgvector
  pgvector:
    external:
      enabled: true
      host: "vectors.example.com"
      port: 5432
      user: "bifrost"
      database: "vectors"
      sslMode: require
      existingSecret: "pgvector-credentials"
      passwordKey: "password"
    maxOpenConns: 20
```

## pgvector (cont. 1)

vectorStore.pgvector.external also takes password or passwordCommand instead of a secret, and connMaxLifetime. maxIdleConns, maxOpenConns, connMaxIdleTime, statementTimeout and idleInTransactionSessionTimeout apply with or without external. See [pgvector](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pgvector.md) for the extension requirements.

## Chromem

Chromem runs inside the Bifrost process, with no external service. Its data stays on one pod and is never shared between replicas.

```yaml theme={null}
vectorStore:
  enabled: true
  type: chromem
  chromem:
    path: "/app/data/chromem"   # empty for a memory-only store
    compress: false
```

A path survives pod restarts only when it is under bifrost.appDir (/app/data by default) and that directory is on a persistent volume: SQLite mode with storage.persistence.enabled: true, the default. With persistence off the chart mounts an emptyDir there, and in PostgreSQL mode it mounts nothing, so leave path empty: the store re-populates after a restart.

Apply any of the vector store options above with:

```bash theme={null}
helm install bifrost bifrost/bifrost \
  --set image.tag=v1.4.11 \
  -f storage-values.yaml
```
