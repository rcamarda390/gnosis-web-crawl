---
title: "Vertex AI: Advanced Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Advanced Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-14.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-16.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Advanced Parameters.

## Advanced Parameters

Use extra_params for embedding-specific options:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/embeddings \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "text-embedding-004",
>     "input": ["text to embed"],
>     "dimensions": 256,
>     "task_type": "RETRIEVAL_DOCUMENT",
>     "title": "Document title",
>     "project_id": "my-gcp-project",
>     "region": "us-central1",
>     "autoTruncate": true
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
>     Provider: schemas.Vertex,
>     Model:    "text-embedding-004",
>     Input: []schemas.EmbeddingInputItem{
> {Content: schemas.EmbeddingContent{{Type: schemas.EmbeddingContentPartTypeText, Text: schemas.Ptr("text to embed")}}},
>     },
>     Params: &schemas.EmbeddingParameters{
>         Dimensions: schemas.Ptr(256),
>         ExtraParams: map[string]interface{}{
>             "task_type": "RETRIEVAL_DOCUMENT",
>             "title": "Document title",
>             "autoTruncate": true,
>         },
>     },
> })
> ```

#### Embedding Parameters

| Parameter | Type | Description |
| - | - | - |
| task_type | string | Task type hint: RETRIEVAL_QUERY, RETRIEVAL_DOCUMENT, SEMANTIC_SIMILARITY, CLASSIFICATION, CLUSTERING (optional) |
| title | string | Optional title to help model produce better embeddings (used with task\_type) |
| autoTruncate | boolean | Auto-truncate input to max tokens (defaults to true) |

## Task Type Effects

Different task types optimize embeddings for specific use cases:

* RETRIEVAL_DOCUMENT - Optimized for documents in retrieval systems
* RETRIEVAL_QUERY - Optimized for queries searching documents
* SEMANTIC_SIMILARITY - Optimized for semantic similarity tasks
* CLASSIFICATION - For classification tasks
* CLUSTERING - For clustering tasks

## Response Conversion

Embeddings response includes vectors and truncation information:

```json theme={null}
{
  "embeddings": [
    {
      "values": [0.1234, -0.5678, ...],
      "statistics": {
        "token_count": 15,
        "truncated": false
      }
    }
  ]
}
```

Response Fields:

* values - Embedding vector as floats
* statistics.token_count - Input token count
* statistics.truncated - Whether input was truncated due to length

## 4. Image Generation

Image Generation is supported for Gemini and Imagen on Vertex AI. The provider automatically routes to the appropriate format based on the model type.
