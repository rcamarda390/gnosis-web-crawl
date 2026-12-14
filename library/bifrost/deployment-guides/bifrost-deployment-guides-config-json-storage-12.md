---
title: "Storage: Qdrant"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Storage: Qdrant."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-11.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-13.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Storage: Qdrant.

## Qdrant

```json theme={null}
{
  "vector_store": {
    "enabled": true,
    "type": "qdrant",
    "config": {
      "host": "env.QDRANT_HOST",
      "port": 6334,
      "api_key": "env.QDRANT_API_KEY",
      "use_tls": false
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| host | - | Qdrant server host (supports env. prefix) |
| port | 6334 | gRPC port |
| api_key | - | API key (supports env. prefix) |
| use_tls | false | Enable TLS |

## Pinecone

Pinecone is external-only.

```json theme={null}
{
  "vector_store": {
    "enabled": true,
    "type": "pinecone",
    "config": {
      "api_key": "env.PINECONE_API_KEY",
      "index_host": "env.PINECONE_INDEX_HOST"
    }
  }
}
```

| Field | Description |
| - | - |
| api_key | Pinecone API key (supports env. prefix) |
| index_host | Index host from Pinecone console (e.g. your-index.svc.us-east1-gcp.pinecone.io) |

## pgvector

pgvector keeps vectors in a PostgreSQL database with the [pgvector](https://github.com/pgvector/pgvector) extension, 0.8.0 or later. It can be the database the config or logs store uses, or a separate one; pgvector opens its own connection pool either way.

```json theme={null}
{
  "vector_store": {
    "enabled": true,
    "type": "pgvector",
    "config": {
      "host": "env.PG_HOST",
      "port": "5432",
      "user": "bifrost",
      "password": "env.PG_PASSWORD",
      "db_name": "bifrost",
      "ssl_mode": "require"
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| host, port, user, db_name, ssl_mode | - | Connection settings, as for a PostgreSQL logs store. All required |
| password / password_command | - | One of the two (password supports env. prefix) |
| max_idle_conns | 5 | Idle connections in pgvector's pool |
| max_open_conns | 50 | Open connections in pgvector's pool |
| conn_max_lifetime | - | Maximum lifetime of a connection. No limit when unset |
| conn_max_idle_time | 5m | How long an idle connection is kept |
| statement_timeout | 120s | Maximum time for one statement. "0" leaves the server default |
| idle_in_transaction_session_timeout | 120s | Ends sessions left idle inside an open transaction. "0" leaves the server default |

See [pgvector](by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pgvector.md) for the extension requirements and how vectors are stored.

## Chromem

Chromem runs inside the Bifrost process, with no external service. Its data stays on one node and is never shared between replicas, so it suits small, single-node setups.

```json theme={null}
{
  "vector_store": {
    "enabled": true,
    "type": "chromem",
    "config": {
      "path": "/app/data/chromem",
      "compress": false
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| path | - | Directory for file persistence. Leave out the config block, or path, for a memory-only store that re-populates on restart |
| compress | false | Gzip-compress persisted documents. Only takes effect with path: the config schema rejects compress: true without it, and Bifrost itself ignores it there |

## Mixed Backend Examples

Each store is configured independently, so you can run the config store and logs store on different backends — or even different database instances. This is useful when config and logs have different scaling, cost, or retention profiles.

> [!NOTE]
>
> In config.json each store carries its own config block, so the two stores can point at entirely separate hosts. The Helm chart shares one PostgreSQL connection across both stores by default; set storage.logsStore.postgres.enabled: true to point the logs store at a separate PostgreSQL instance. See [Separate PostgreSQL for Logs](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md).
