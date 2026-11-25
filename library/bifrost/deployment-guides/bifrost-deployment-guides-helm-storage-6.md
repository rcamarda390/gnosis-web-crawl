---
title: "Storage: ClickHouse Logs Store (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: ClickHouse Logs Store (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-7.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: ClickHouse Logs Store (cont. 1).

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

## ClickHouse Logs Store (cont. 2)

| Parameter | Description | Default |
| - | - | - |
| storage.logsStore.type | Set to clickhouse | "" |
| storage.logsStore.clickhouse.host | ClickHouse host (required) | - |
| storage.logsStore.clickhouse.port | Port as a string. Defaults by protocol: native 9000 (9440 TLS), http 8123 (8443 TLS) | protocol-based |
| storage.logsStore.clickhouse.database | Database name | default |
| storage.logsStore.clickhouse.username | ClickHouse user | - |
| storage.logsStore.clickhouse.password | ClickHouse password (supports env. prefix) | - |
| storage.logsStore.clickhouse.protocol | Wire protocol: native or http | native |
| storage.logsStore.clickhouse.secure | Enable TLS | false |
| storage.logsStore.clickhouse.dialTimeout | Connection dial timeout in milliseconds | 10000 |
| storage.logsStore.clickhouse.maxQuerySize | ClickHouse max_query_size in bytes, the longest SQL text the server parses. Raise it if team-scoped log reads fail with "Max query size exceeded" | 16777216 |
| storage.logsStore.clickhouse.cluster | Optional cluster name; runs DDL ON CLUSTER with replicated engines | "" |

> [!NOTE]
>
> With ClickHouse, the table TTL comes from logs_store.retention_days, which the chart does not expose yet. Set it in config.json directly if you need ClickHouse to expire rows on its own. Background log cleanup is controlled separately by bifrost.client.logRetentionDays. The PostgreSQL-only matviewRefreshInterval and matviewRefreshTimeout settings have no effect on ClickHouse.

> [!NOTE]
>
> The ClickHouse user needs DDL rights and read access to a few system tables. See [Required privileges](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md) for the exact grants.

## Object Storage for Logs

Offload large request/response payloads from the database to S3, GCS, or Azure Blob Storage. The DB retains only lightweight index records; payloads are fetched on demand.
