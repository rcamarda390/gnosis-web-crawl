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
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-15.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-17.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Request Parameters.

## Request Parameters

### Core Parameter Mapping

| Parameter | Vertex Handling | Notes |
| - | - | - |
| model | Mapped to deployment/model identifier | Model type detected automatically |
| prompt | Model-specific conversion | Converted per underlying provider (Gemini/Imagen) |
| All other params | Model-specific conversion | Converted per underlying provider |

### Model Type Detection

Vertex automatically detects the model type and uses the appropriate conversion:

1. Gemini Models: Uses Gemini format (same as [Gemini Image Generation](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md))
2. Imagen Models: Uses Imagen format (detected via IsImagenModel())

### Configuration

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/generations \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "vertex/imagen-4.0-generate-001",
>     "prompt": "A sunset over the mountains",
>     "size": "1024x1024",
>     "n": 2,
>     "project_id": "my-gcp-project",
>     "region": "us-central1"
>   }' \
>   -H "X-Goog-Authorization: Bearer {token}"
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
>     Provider: schemas.Vertex,
>     Model:    "imagen-4.0-generate-001",
>     Input: &schemas.ImageGenerationInput{
>         Prompt: "A sunset over the mountains",
>     },
>     Params: &schemas.ImageGenerationParameters{
>         Size: schemas.Ptr("1024x1024"),
>         N:    schemas.Ptr(2),
>     },
> })
> ```

## Request Conversion

Vertex converts requests based on model type:

* Gemini Models: Uses gemini.ToGeminiImageGenerationRequest() - same conversion as standard Gemini (see [Gemini Image Generation](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md))
* Imagen Models: Uses gemini.ToImagenImageGenerationRequest() - Imagen-specific format with size/aspect ratio conversion

All request bodies are converted to map[string]interface{} and the region field is removed before sending to Vertex API.

## Response Conversion

* Gemini Models: Responses converted using GenerateContentResponse.ToBifrostImageGenerationResponse() - same as standard Gemini
* Imagen Models: Responses converted using GeminiImagenResponse.ToBifrostImageGenerationResponse() - Imagen-specific format

## Endpoint Selection

The provider automatically selects the endpoint based on model type:

* Fine-tuned models: /v1beta1/projects/{projectNumber}/locations/{region}/endpoints/{deployment}:generateContent
* Imagen models: /v1/projects/{projectID}/locations/{region}/publishers/google/models/{model}:predict
* Gemini models: /v1/projects/{projectID}/locations/{region}/publishers/google/models/{model}:generateContent

## Streaming

Image generation streaming is not supported by Vertex AI.
