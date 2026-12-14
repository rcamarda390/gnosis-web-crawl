---
title: "Vertex AI: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-13.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-15.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Request Parameters.

## Request Parameters

### Core Parameter Mapping

| Parameter | Vertex Handling | Notes |
| - | - | - |
| instructions | Becomes system message | Model-specific conversion |
| input | Converted to messages | String or array support |
| max_output_tokens | Model-specific field mapping | Gemini vs Anthropic conversion |
| All other params | Model-specific conversion | Converted per underlying provider |

### Gemini Models

For Gemini models, conversion follows Gemini's Responses API format.

### Anthropic Models (Claude)

For Anthropic models, conversion follows Anthropic's message format:

* instructions becomes system message
* reasoning mapped to thinking structure

### Configuration

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/responses \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "vertex/claude-3-5-sonnet",
>     "input": "What is AI?",
>     "instructions": "You are a helpful assistant",
>     "project_id": "my-gcp-project",
>     "region": "us-central1"
>   }' \
>   -H "X-Goog-Authorization: Bearer {token}"
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
>     Provider: schemas.Vertex,
>     Model:    "claude-3-5-sonnet",
>     Input:    messages,
>     Params: &schemas.ResponsesParameters{
>         Instructions: schemas.Ptr("You are a helpful assistant"),
>     },
> })
> ```

### Special Handling

* Endpoint: /v1/messages (Anthropic format)
* anthropic_version set to vertex-2023-10-16 automatically
* Model and region fields removed from request
* Raw request body passthrough supported

Refer to [Anthropic Responses API](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md) for parameter details.

## 3. Embeddings

Embeddings are supported for Gemini and other models that support embedding generation.

Several inputs in one request. Text embedding models such as text-embedding-005 take every input in one :predict call. gemini-embedding-001 accepts only one input per request, so send a separate request for each input. gemini-embedding-2 models use :embedContent for a single input and :batchEmbedContents for several, returning one vector per input in input order. A batch holds at most 250 inputs. Vertex requires every input in a batch to use the same dimensions and truncation setting, which holds because request-level parameters apply to every input.

## Core Parameters

| Parameter | Vertex Mapping | Notes |
| - | - | - |
| input | instances[].content | Text to embed |
| dimensions | parameters.outputDimensionality | Optional output size |
