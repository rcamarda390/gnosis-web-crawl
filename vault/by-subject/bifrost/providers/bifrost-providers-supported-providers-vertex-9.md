---
title: "Vertex AI: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: Request Parameters."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-8", "bifrost-providers-supported-providers-vertex-10"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: Request Parameters.

## Request Parameters

### Core Parameter Mapping

| Parameter | Vertex Handling | Notes |
| - | - | - |
| `instructions` | Becomes system message | Model-specific conversion |
| `input` | Converted to messages | String or array support |
| `max_output_tokens` | Model-specific field mapping | Gemini vs Anthropic conversion |
| All other params | Model-specific conversion | Converted per underlying provider |

### Gemini Models

For Gemini models, conversion follows Gemini's Responses API format.

### Anthropic Models (Claude)

For Anthropic models, conversion follows Anthropic's message format:

* `instructions` becomes system message
* `reasoning` mapped to `thinking` structure

### Configuration

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/responses \
      -H "Content-Type: application/json" \
      -d '{
        "model": "vertex/claude-3-5-sonnet",
        "input": "What is AI?",
        "instructions": "You are a helpful assistant",
        "project_id": "my-gcp-project",
        "region": "us-central1"
      }' \
      -H "X-Goog-Authorization: Bearer {token}"
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
        Provider: schemas.Vertex,
        Model:    "claude-3-5-sonnet",
        Input:    messages,
        Params: &schemas.ResponsesParameters{
            Instructions: schemas.Ptr("You are a helpful assistant"),
        },
    })
    ```
  </Tab>
</Tabs>

### Special Handling

* Endpoint: `/v1/messages` (Anthropic format)
* `anthropic_version` set to `vertex-2023-10-16` automatically
* Model and region fields removed from request
* Raw request body passthrough supported

Refer to [Anthropic Responses API](/providers/supported-providers/anthropic#2-responses-api) for parameter details.

***

## 3. Embeddings

Embeddings are supported for Gemini and other models that support embedding generation.

## Core Parameters

| Parameter | Vertex Mapping | Notes |
| - | - | - |
| `input` | `instances[].content` | Text to embed |
| `dimensions` | `parameters.outputDimensionality` | Optional output size |

## Advanced Parameters

Use `extra_params` for embedding-specific options:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/embeddings \
      -H "Content-Type: application/json" \
      -d '{
        "model": "text-embedding-004",
        "input": ["text to embed"],
        "dimensions": 256,
        "task_type": "RETRIEVAL_DOCUMENT",
        "title": "Document title",
        "project_id": "my-gcp-project",
        "region": "us-central1",
        "autoTruncate": true
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
        Provider: schemas.Vertex,
        Model:    "text-embedding-004",
        Input: &schemas.EmbeddingInput{
            Texts: []string{"text to embed"},
        },
        Params: &schemas.EmbeddingParameters{
            Dimensions: schemas.Ptr(256),
            ExtraParams: map[string]interface{}{
                "task_type": "RETRIEVAL_DOCUMENT",
                "title": "Document title",
                "autoTruncate": true,
            },
        },
    })
    ```
  </Tab>
</Tabs>

#### Embedding Parameters

| Parameter | Type | Description |
| - | - | - |
| `task_type` | string | Task type hint: `RETRIEVAL_QUERY`, `RETRIEVAL_DOCUMENT`, `SEMANTIC_SIMILARITY`, `CLASSIFICATION`, `CLUSTERING` (optional) |
| `title` | string | Optional title to help model produce better embeddings (used with task\_type) |
| `autoTruncate` | boolean | Auto-truncate input to max tokens (defaults to true) |
