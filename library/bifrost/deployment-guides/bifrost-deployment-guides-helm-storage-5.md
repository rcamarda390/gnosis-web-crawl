---
title: "Storage: Mixed Backend (Config = Postgres, Logs = SQLite)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Mixed Backend (Config = Postgres, Logs = SQLite)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-6.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Mixed Backend (Config = Postgres, Logs = SQLite).

## Mixed Backend (Config = Postgres, Logs = SQLite)

Run the config store on PostgreSQL (fast lookups, shared across replicas) while keeping logs on SQLite (simpler, cheaper for append-heavy workloads).

```yaml theme={null}
# mixed-values.yaml
image:
  tag: "v1.4.11"

storage:
  mode: sqlite           # default fallback
  configStore:
    type: postgres       # override: config uses postgres
  logsStore:
    type: sqlite         # explicit: logs use sqlite
  persistence:
    enabled: true
    size: 20Gi           # for the SQLite logs store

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
  encryptionKey: "your-32-byte-encryption-key-here"
```

```bash theme={null}
kubectl create secret generic postgres-credentials \
  --from-literal=password='your-postgres-password'

helm install bifrost bifrost/bifrost -f mixed-values.yaml
```

> [!NOTE]
>
> In mixed mode, Bifrost deploys a StatefulSet (because SQLite is in use) with both a PostgreSQL connection and a local PVC for the SQLite log store.

PostgreSQL connection pool tuning (high log volume):

```yaml theme={null}
storage:
  configStore:
    type: postgres
    maxIdleConns: 5
    maxOpenConns: 50
    statementTimeout: "120s"                 # server-side statement_timeout per pool connection
    idleInTransactionSessionTimeout: "120s"  # ends sessions left idle inside an open transaction
  logsStore:
    type: postgres
    maxIdleConns: 10
    maxOpenConns: 100
    statementTimeout: "120s"
    idleInTransactionSessionTimeout: "120s"
```

## Mixed Backend (Config = Postgres, Logs = SQLite) (cont. 1)

statementTimeout and idleInTransactionSessionTimeout are Go duration strings (default 120s) that Bifrost sets on every runtime pool connection, so a runaway query or an abandoned transaction cannot hold a connection and its locks indefinitely. Set "0" to keep the PostgreSQL server default. Migrations and background index builds are never bound by statementTimeout.

## ClickHouse Logs Store

ClickHouse is a column-oriented backend for the logs store, built for high-volume log ingestion and fast analytical queries at scale. Set storage.logsStore.type: clickhouse and provide a storage.logsStore.clickhouse block. The config store stays on SQLite or PostgreSQL.

> [!NOTE]
>
> ClickHouse applies to the logs store only. storage.configStore.type must remain sqlite or postgres. The chart does not deploy ClickHouse for you — point Bifrost at an existing ClickHouse instance (self-managed or ClickHouse Cloud).

```bash theme={null}
kubectl create secret generic postgres-credentials \
  --from-literal=password='your-postgres-password'

kubectl create secret generic clickhouse-credentials \
  --from-literal=password='your-clickhouse-password'
```
