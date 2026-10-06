---
title: "Qdrant"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/qdrant.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Qdrant."
relates_to: []
---

# Qdrant

> Source: https://docs.getbifrost.ai/integrations/vector-databases/qdrant.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Qdrant.

> Qdrant vector database integration for semantic caching in Bifrost.

## Qdrant

[Qdrant](https://qdrant.tech/) is a high-performance vector search engine built in Rust.

## Setup & Installation

**Local Qdrant:**

```bash theme={null}
# Using Docker
docker run -d \
  --name qdrant \
  -p 6333:6333 \
  -p 6334:6334 \
  -v $(pwd)/qdrant_storage:/qdrant/storage \
  qdrant/qdrant:latest
```

**Qdrant Cloud:**
Sign up at [cloud.qdrant.io](https://cloud.qdrant.io)

## Configuration Options

<Tabs group="qdrant-config">
  <Tab title="Go SDK">
    ```go theme={null}
    vectorConfig := &vectorstore.Config{
        Enabled: true,
        Type:    vectorstore.VectorStoreTypeQdrant,
        Config: vectorstore.QdrantConfig{
            Host:   "localhost",
            Port:   6334,
            APIKey: "",
            UseTLS: false,
        },
    }

    store, err := vectorstore.NewVectorStore(context.Background(), vectorConfig, logger)
    ```
  </Tab>

  <Tab title="config.json">
    **Local Setup:**

    ```json theme={null}
    {
      "vector_store": {
        "enabled": true,
        "type": "qdrant",
        "config": {
          "host": "localhost",
          "port": 6334
        }
      }
    }
    ```

    **Cloud Setup:**

    ```json theme={null}
    {
      "vector_store": {
        "enabled": true,
        "type": "qdrant",
        "config": {
          "host": "your-qdrant-cluster.cloud.qdrant.io",
          "port": 6334,
          "api_key": "your-qdrant-api-key",
          "use_tls": true
        }
      }
    }
    ```
  </Tab>
</Tabs>

## Configuration Reference

| Field | Type | Default | Description |
| - | - | - | - |
| `host` | string | — | Qdrant server host. Supports `env.VAR_NAME` syntax. **Required.** |
| `port` | integer | `6334` | gRPC port. Bifrost always uses the gRPC interface. |
| `api_key` | string | — | API key for Qdrant Cloud authentication. Supports `env.VAR_NAME` syntax. |
| `use_tls` | boolean | `false` | Enable TLS. Required for Qdrant Cloud. |
| `max_recv_msg_size_mb` | integer | `64` | gRPC max receive message size in MB. Increase when caching large payloads (e.g. base64-encoded image generation responses exceed the default). |

<Note>
  Qdrant uses port 6334 for gRPC and port 6333 for REST. Bifrost uses the gRPC port.
</Note>

<Warning>
  Qdrant requires all IDs to be valid UUIDs. Use `uuid.New().String()` to generate IDs.
</Warning>

For the VectorStore interface API and usage examples, see [Vector Store Architecture](/architecture/framework/vector-store). For semantic caching setup, see [Semantic Caching](/features/semantic-caching).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
