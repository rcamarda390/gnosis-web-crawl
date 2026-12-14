---
title: "Storage: Object Storage for Logs (cont. 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Storage: Object Storage for Logs (cont. 6)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-10.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-12.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Storage: Object Storage for Logs (cont. 6).

## Object Storage for Logs (cont. 6)

| Table | Fields |
| - | - |
| logs | provider, model, status, object_type, virtual_key_id, virtual_key_name, selected_key_id, selected_key_name, routing_rule_id, routing_rule_name, alias, app, stream, has_error, date, team_id, team_name, customer_id, customer_name |
| mcp_logs | tool_name, server_label, status, virtual_key_id, virtual_key_name, app, has_error, date, team_id, team_name, customer_id, customer_name |
| agent_logs | agent_name, operation, record_kind, status, virtual_key_id, virtual_key_name, has_error, date, team_id, team_name, customer_id, customer_name |
| relay_logs | relay_name, kind, status, method, model, app, virtual_key_id, virtual_key_name, has_error, date, team_id, team_name, customer_id, customer_name |

On Bifrost Enterprise every table can also use user_id, user_name, business_unit_id, business_unit_name, project_id and project_name.

Tags are written when an object is uploaded. Objects already in the bucket keep the tags they were written with.

#### Several regions, one logs database

When deployments in different regions share a logs database and each uploads to its own bucket, give each bucket an id and list the other regions' buckets under object_storage_peers. Each log row records which bucket holds its payload, so every region can open and delete every log. A node reads from and deletes in peer buckets but never writes to them; the reachability check at startup is a single read under the peer's prefix.

```json theme={null}
{
  "logs_store": {
    "object_storage": { "id": "ap-south-1", "type": "s3", "bucket": "bifrost-logs-mumbai", "region": "ap-south-1" },
    "object_storage_peers": [
      { "id": "ap-southeast-1", "type": "s3", "bucket": "bifrost-logs-singapore", "region": "ap-southeast-1" }
    ]
  }
}
```

See [Multiple regions with one logs database](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md) for permissions, retention and the rules for ids.

## vector\_store

A vector store is required for [semantic caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md). Choose from Weaviate, Redis/Valkey, Qdrant, Pinecone, pgvector, or Chromem.

## Weaviate

```json theme={null}
{
  "vector_store": {
    "enabled": true,
    "type": "weaviate",
    "config": {
      "scheme": "http",
      "host": "localhost:8080",
      "api_key": "env.WEAVIATE_API_KEY",
      "grpc_config": {
        "host": "localhost:50051",
        "secured": false
      }
    }
  }
}
```

| Field | Required | Description |
| - | - | - |
| scheme | Yes | "http" or "https" |
| host | Yes | Weaviate server host and port |
| api_key | No | Weaviate API key (supports env. prefix) |
| grpc_config.host | No | gRPC host for faster vector operations |
| grpc_config.secured | No | Use TLS for gRPC connection |

## Redis / Valkey

```json theme={null}
{
  "vector_store": {
    "enabled": true,
    "type": "redis",
    "config": {
      "addr": "env.REDIS_ADDR",
      "password": "env.REDIS_PASSWORD",
      "db": 0,
      "use_tls": false
    }
  }
}
```

AWS MemoryDB (cluster mode):

```json theme={null}
{
  "vector_store": {
    "enabled": true,
    "type": "redis",
    "config": {
      "addr": "env.MEMORYDB_ENDPOINT",
      "password": "env.MEMORYDB_PASSWORD",
      "use_tls": true,
      "cluster_mode": true
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| addr | - | Redis/Valkey address host:port (supports env. prefix) |
| password | - | Redis AUTH password (supports env. prefix) |
| db | 0 | Redis database number |
| use_tls | false | Enable TLS |
| cluster_mode | false | Enable cluster mode (required for MemoryDB; db must be 0) |
| pool_size | - | Maximum socket connections |
