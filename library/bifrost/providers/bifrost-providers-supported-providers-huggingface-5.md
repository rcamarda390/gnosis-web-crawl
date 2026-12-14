---
title: "Hugging Face: Response Conversion"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Hugging Face: Response Conversion."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-6.md
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Hugging Face: Response Conversion.

## Response Conversion

Each provider's response is converted to Bifrost's unified BifrostImageGenerationResponse format:

* hf-inference: Raw bytes → base64-encoded in b64_json
* fal-ai: images[] array → ImageData[] with url and/or b64_json
* nebius: Uses Nebius converter → Bifrost format
* together: data[] array → ImageData[] with b64_json and/or url

## Image Generation Streaming

Only fal-ai supports streaming for HuggingFace image generation. Streaming uses Server-Sent Events (SSE) format.

#### Streaming Request Format

```go theme={null}
type HuggingFaceFalAIImageStreamRequest struct {
    Prompt                string                `json:"prompt"`
    ResponseFormat        *string               `json:"response_format,omitempty"`
    NumImages             *int                  `json:"num_images,omitempty"`
    ImageSize             *HuggingFaceFalAISize `json:"image_size,omitempty"`
    // ... same parameters as non-streaming
}
```

#### Streaming Response Format

* Event Type: Server-Sent Events with data: prefix
* Chunk Format: Each SSE event contains JSON with images[] array
* Stream Processing:
  * Each image in images[] becomes a separate stream chunk
  * Chunks have type: "partial" until stream completion
  * Final chunk has type: "completed" with the last image data
  * Images can be delivered as url (public URL) or b64_json (base64-encoded)
* URL Pattern: /fal-ai/{model_id}/stream (appended to base URL)

#### Streaming Behavior

* Chunk Indexing: Each chunk has an Index field (0, 1, 2, ...) and ChunkIndex for ordering
* Completion: Final chunk includes all image data from the last SSE event
* Error Handling: Errors in SSE format are parsed and sent as BifrostError chunks

## Example Usage

> [tab] Gateway - fal-ai
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/generations \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "huggingface/fal-ai/fal-ai/flux/dev",
>     "prompt": "A futuristic cityscape at sunset",
>     "size": "1024x1024",
>     "n": 2,
>     "output_format": "png",
>     "response_format": "url"
>   }'
> ```

> [tab] Gateway - Streaming (fal-ai only)
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/generations \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "huggingface/fal-ai/fal-ai/flux/dev",
>     "prompt": "A futuristic cityscape at sunset",
>     "size": "1024x1024",
>     "stream": true
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
>     Provider: schemas.HuggingFace,
>     Model:    "huggingface/fal-ai/fal-ai/flux/dev",
>     Input: &schemas.ImageGenerationInput{
>         Prompt: "A futuristic cityscape at sunset",
>     },
>     Params: &schemas.ImageGenerationParameters{
>         Size:         schemas.Ptr("1024x1024"),
>         N:            schemas.Ptr(2),
>         OutputFormat: schemas.Ptr("png"),
>         ResponseFormat: schemas.Ptr("url"),
>         Seed:         schemas.Ptr(42),
>         NegativePrompt: schemas.Ptr("blurry, low quality"),
>         NumInferenceSteps: schemas.Ptr(50),
>         ExtraParams: map[string]interface{}{
>             "guidance_scale": 7.5,
>             "acceleration": "t4",
>             "enable_prompt_expansion": true,
>         },
>     },
> })
> ```
