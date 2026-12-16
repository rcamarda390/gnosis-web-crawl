---
title: "Pinecone"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/pinecone.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Pinecone."
relates_to:
---

# Pinecone

> Source: https://docs.getbifrost.ai/integrations/vector-databases/pinecone.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pinecone.

> Pinecone vector database integration for semantic caching in Bifrost.

## Pinecone

[Pinecone](https://www.pinecone.io/) is a managed vector database service designed for machine learning applications, offering both serverless and pod-based deployment options.

## Key Features

* Managed Service: Fully managed with no infrastructure to maintain
* Serverless Option: Pay-per-use pricing with automatic scaling
* High Performance: Optimized for low-latency vector search
* Metadata Filtering: Advanced filtering on vector metadata
* Namespaces: Organize vectors into separate namespaces within an index

## Setup & Installation

Pinecone Cloud:

* Sign up at [pinecone.io](https://www.pinecone.io/)
* Create a new index with the desired dimensions
* Get your API key and index host URL from the console

Local Development (Pinecone Local):

```bash theme={null}
docker run -d \
  --name pinecone-local \
  -p 5081:5081 \
  ghcr.io/pinecone-io/pinecone-index:latest
```

## Configuration Options

> [tab] Go SDK
>
> ```go theme={null}
> vectorConfig := &vectorstore.Config{
>     Enabled: true,
>     Type:    vectorstore.VectorStoreTypePinecone,
>     Config: vectorstore.PineconeConfig{
>         APIKey:    "your-pinecone-api-key",
>         IndexHost: "your-index-host.svc.environment.pinecone.io",
>     },
> }
>
> store, err := vectorstore.NewVectorStore(context.Background(), vectorConfig, logger)
> ```

> [tab] config.json
>
> Cloud Setup:
>
> ```json theme={null}
> {
>   "vector_store": {
>     "enabled": true,
>     "type": "pinecone",
>     "config": {
>       "api_key": "your-pinecone-api-key",
>       "index_host": "your-index-host.svc.environment.pinecone.io"
>     }
>   }
> }
> ```
>
> Local Development:
>
> ```json theme={null}
> {
>   "vector_store": {
>     "enabled": true,
>     "type": "pinecone",
>     "config": {
>       "api_key": "pclocal",
>       "index_host": "localhost:5081"
>     }
>   }
> }
> ```

> [!NOTE]
>
> For local development with Pinecone Local, any API key value works (e.g., "pclocal"). The index host should point to localhost:5081 by default.

> [!WARNING]
>
> Pinecone requires all IDs to be unique strings. Namespaces are created automatically when you first upsert vectors.

For the VectorStore interface API and usage examples, see [Vector Store Architecture](by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md). For semantic caching setup, see [Semantic Caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md).
