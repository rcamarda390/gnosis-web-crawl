---
title: "Storage: ClickHouse"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: ClickHouse."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-4.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: ClickHouse.

## ClickHouse

A column-oriented backend built for high-volume log ingestion and fast analytical queries. Best suited for large-scale deployments where log throughput and dashboard query performance on big time ranges matter more than operational simplicity.

> [!NOTE]
>
> ClickHouse is a logs_store-only backend. The config_store supports only sqlite and postgres — pair a ClickHouse logs store with a SQLite or PostgreSQL config store (see Mixed Backend Examples).

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "clickhouse",
    "retention_days": 30,
    "config": {
      "host": "env.CLICKHOUSE_HOST",
      "port": "9000",
      "database": "bifrost",
      "username": "env.CLICKHOUSE_USER",
      "password": "env.CLICKHOUSE_PASSWORD"
    }
  }
}
```

host is the only required field; the rest have sensible defaults.

| Field | Default | Description |
| - | - | - |
| host | - | Required. ClickHouse host (supports env. prefix) |
| port | protocol-based | Port as a string. Defaults by protocol: native 9000 (9440 with TLS), http 8123 (8443 with TLS) |
| database | default | Database name (supports env. prefix) |
| username | - | ClickHouse user (supports env. prefix) |
| password | - | ClickHouse password (supports env. prefix) |
| protocol | native | Wire protocol: "native" or "http" |
| secure | false | Enable TLS |
| dial_timeout | 10000 | Connection dial timeout in milliseconds |
| max_query_size | 16777216 | ClickHouse max_query_size setting in bytes. Team-scoped log reads put every member and virtual key id in the SQL, so large teams need more than the 256 KiB server default. Lower it if your ClickHouse profile caps this setting |
| cluster | - | Optional cluster name. When set, DDL runs ON CLUSTER with replicated table engines for a clustered ClickHouse deployment |

TLS + HTTP protocol against a managed ClickHouse (e.g. ClickHouse Cloud):

## ClickHouse (cont. 1)

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "clickhouse",
    "retention_days": 30,
    "config": {
      "host": "env.CLICKHOUSE_HOST",
      "port": "8443",
      "database": "bifrost",
      "username": "env.CLICKHOUSE_USER",
      "password": "env.CLICKHOUSE_PASSWORD",
      "protocol": "http",
      "secure": true
    }
  }
}
```

Clustered ClickHouse — set cluster so tables are created with replicated engines across the cluster:

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "clickhouse",
    "config": {
      "host": "env.CLICKHOUSE_HOST",
      "database": "bifrost",
      "username": "env.CLICKHOUSE_USER",
      "password": "env.CLICKHOUSE_PASSWORD",
      "cluster": "my_cluster"
    }
  }
}
```

> [!NOTE]
>
> With ClickHouse, retention_days is enforced by a native table TTL rather than a background delete job. The TTL is reconciled on every startup, so changing retention_days later updates the existing logs, mcp_tool_logs and webhook_deliveries tables (metadata only; expired rows are dropped by ClickHouse's regular TTL merges). Setting it to 0 (or omitting it) leaves any existing TTL untouched and creates new tables without one, so ClickHouse itself never expires rows unless you manage the TTL yourself. Background cleanup is controlled separately by client_config.log_retention_days; on ClickHouse each run is a single lightweight DELETE FROM ... WHERE created_at < cutoff, as are the periodic sweeps of stale processing rows, so setting both is safe. Lightweight deletes require ClickHouse 24.4 or newer. matview_refresh_interval and matview_refresh_timeout do not apply - they are PostgreSQL-only settings for materialized views.

#### Required privileges

Bifrost creates and evolves its own tables on every startup, so the ClickHouse user needs DDL rights as well as read and write access. The database itself must already exist. Bifrost does not create it.
