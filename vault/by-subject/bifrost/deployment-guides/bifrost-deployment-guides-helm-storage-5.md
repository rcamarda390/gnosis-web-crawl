---
title: "Storage: Mixed Backend (Config = Postgres, Logs = SQLite)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Storage: Mixed Backend (Config = Postgres, Logs = SQLite)."
relates_to: ["bifrost-deployment-guides-helm-storage", "bifrost-deployment-guides-helm-storage-4", "bifrost-deployment-guides-helm-storage-6"]
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Storage: Mixed Backend (Config = Postgres, Logs = SQLite).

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

<Note>
  In mixed mode, Bifrost deploys a StatefulSet (because SQLite is in use) with both a PostgreSQL connection and a local PVC for the SQLite log store.
</Note>

**PostgreSQL connection pool tuning** (high log volume):

```yaml theme={null}
storage:
  configStore:
    type: postgres
    maxIdleConns: 5
    maxOpenConns: 50
  logsStore:
    type: postgres
    maxIdleConns: 10
    maxOpenConns: 100
```

***

## ClickHouse Logs Store

ClickHouse is a column-oriented backend for the **logs store**, built for high-volume log ingestion and fast analytical queries at scale. Set `storage.logsStore.type: clickhouse` and provide a `storage.logsStore.clickhouse` block. The config store stays on SQLite or PostgreSQL.

<Note>
  ClickHouse applies to the logs store only. `storage.configStore.type` must remain `sqlite` or `postgres`. The chart does **not** deploy ClickHouse for you — point Bifrost at an existing ClickHouse instance (self-managed or ClickHouse Cloud).
</Note>

```bash theme={null}
kubectl create secret generic postgres-credentials \
  --from-literal=password='your-postgres-password'

kubectl create secret generic clickhouse-credentials \
  --from-literal=password='your-clickhouse-password'
```

## ClickHouse Logs Store (cont. 1)

```yaml theme={null}
# clickhouse-logs-values.yaml
image:
  tag: "v1.4.11"

storage:
  mode: postgres            # config store backend
  configStore:
    type: postgres          # config store: sqlite or postgres only
  logsStore:
    type: clickhouse
    clickhouse:
      host: "clickhouse.default.svc.cluster.local"  # required
      port: "9000"          # native 9000 (9440 TLS); http 8123 (8443 TLS)
      database: "bifrost"
      username: "default"
      password: "env.CLICKHOUSE_PASSWORD"
      protocol: "native"    # native or http
      secure: false         # enable TLS
      dialTimeout: 10000    # dial timeout in milliseconds
      cluster: ""           # optional; runs DDL ON CLUSTER with replicated engines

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

# inject the ClickHouse password as an env var referenced by password: "env.CLICKHOUSE_PASSWORD" above
env:
  - name: CLICKHOUSE_PASSWORD
    valueFrom:
      secretKeyRef:
        name: clickhouse-credentials
        key: password

bifrost:
  encryptionKey: "your-32-byte-encryption-key-here"
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f clickhouse-logs-values.yaml
```
