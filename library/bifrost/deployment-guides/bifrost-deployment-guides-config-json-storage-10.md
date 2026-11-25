---
title: "Storage: vector\\_store"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: vector\\_store."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-9.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-11.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: vector\_store.

## vector\_store

A vector store is required for [semantic caching](https://docs.getbifrost.ai/features/semantic-caching.md). Choose from Weaviate, Redis/Valkey, Qdrant, or Pinecone.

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

## Mixed Backend Examples

Each store is configured independently, so you can run the config store and logs store on different backends — or even different database instances. This is useful when config and logs have different scaling, cost, or retention profiles.

> [!NOTE]
>
> In config.json each store carries its own config block, so the two stores can point at entirely separate hosts. The Helm chart shares one PostgreSQL connection across both stores by default; set storage.logsStore.postgres.enabled: true to point the logs store at a separate PostgreSQL instance. See [Separate PostgreSQL for Logs](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md).
