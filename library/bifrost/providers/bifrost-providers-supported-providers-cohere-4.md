---
title: "Cohere: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cohere.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cohere: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cohere.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cohere-3.md
---

# Cohere

> Source: https://docs.getbifrost.ai/providers/supported-providers/cohere.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cohere: Request Parameters.

## Request Parameters

### Parameter Mapping

| Parameter | Transformation |
| - | - |
| input (text or array) | Converted to texts array |
| dimensions | Renamed to output_dimension |
| input_type | Via extra_params (required, defaults to "search_document") |
| embedding_types | Via extra_params (array of embedding types) |
| truncate | Via extra_params (how to handle long inputs) |
| max_tokens | Via extra_params (max tokens to embed per input) |

### Extra Parameters

Use extra_params for Cohere-specific embedding options:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/embeddings \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "cohere/embed-english-v3.0",
>     "input": ["text to embed"],
>     "input_type": "search_query",
>     "embedding_types": ["float"],
>     "truncate": "START"
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
>     Provider: schemas.Cohere,
>     Model:    "cohere/embed-english-v3.0",
>     Input: []schemas.EmbeddingContent{
> {{Type: schemas.EmbeddingContentPartTypeText, Text: schemas.Ptr("text to embed")}},
>     },
>     Params: &schemas.EmbeddingParameters{
>         Dimensions: schemas.Ptr(1024),
>         ExtraParams: map[string]interface{}{
>             "input_type": "search_query",
>             "embedding_types": []string{"float"},
>             "truncate": "START",
>         },
>     },
> })
> ```

### Critical Notes

* Input Type Required: Cohere v3+ models require input_type parameter (defaults to "search_document")
* Embedding Types: Specify which embedding types to return (e.g., "float", "int8")

## Response Conversion

* embeddings.float → data[].embedding
* meta.tokens → usage information
* Multiple embedding types handled

## 4. List Models

Request: GET /v1/models?page_size={defaultPageSize}

Field mapping: Model data converted to standard format

Pagination: Cursor-based with next_page_token

Note: endpoint and default_only filters available via extra_params
