---
title: "Replicate: Input Image Field Mapping"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Replicate: Input Image Field Mapping."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-5.md
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Replicate: Input Image Field Mapping.

## Input Image Field Mapping

Important: Different Replicate models expect input images in different fields. Bifrost automatically maps input_images to the correct field based on the model.

Field Mapping by Model:

| Field | Models |
| - | - |
| image_prompt | black-forest-labs/flux-1.1-pro black-forest-labs/flux-1.1-pro-ultra black-forest-labs/flux-pro black-forest-labs/flux-1.1-pro-ultra-finetuned |
| input_image | black-forest-labs/flux-kontext-pro black-forest-labs/flux-kontext-max black-forest-labs/flux-kontext-dev |
| image | black-forest-labs/flux-dev black-forest-labs/flux-fill-pro black-forest-labs/flux-dev-lora black-forest-labs/flux-krea-dev |
| input_images | All other models (default) |

> [!NOTE]
>
> For models that expect a single image field (image_prompt, input_image, image), only the first image from the input_images array is used.

## Example

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/generations \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "replicate/black-forest-labs/flux-schnell",
>     "prompt": "A serene mountain landscape at sunset",
>     "aspect_ratio": "16:9",
>     "output_format": "webp",
>     "num_inference_steps": 4,
>     "seed": 42
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
>     Provider: schemas.Replicate,
>     Model:    "black-forest-labs/flux-schnell",
>     Input: &schemas.ImageGenerationInput{
>         Prompt: "A serene mountain landscape at sunset",
>     },
>     Params: &schemas.ImageGenerationParameters{
>         AspectRatio: schemas.Ptr("16:9"),
>         OutputFormat: schemas.Ptr("webp"),
>         NumInferenceSteps: schemas.Ptr(4),
>         Seed: schemas.Ptr(42),
>     },
> })
> ```

## Response Conversion

Replicate output can be:

* Single URL: String → data[0].url
* Multiple URLs: Array → data[i].url for each image
* Data URIs: Base64-encoded images in data URI format

```json theme={null}
{
  "id": "xyz789",
  "created": 1234567890,
  "model": "black-forest-labs/flux-schnell",
  "data": [
    {
      "url": "https://replicate.delivery/pbxt/...",
      "index": 0
    }
  ],
  "usage": {
    "input_tokens": 15,
    "output_tokens": 0,
    "total_tokens": 15
  }
}
```

## Streaming

Image generation streaming provides progressive image updates as data URIs:

SSE Events:

* output: Data URI chunk (partial image)
* done: Final completion with reason
* error: Error details

Flow:

1. Each output event contains a complete data URI (e.g., data:image/webp;base64,...)
2. Progressive refinement shows generation progress
3. done event signals completion with final image
4. Each chunk includes Index, ChunkIndex, and B64JSON fields

## 5. Image Edit

Image edit runs as a prediction like image generation. You send one or more input images plus a prompt; the model returns edited image(s). The same input image field mapping as Image Generation applies (see Field Mapping by Model below).

Endpoint: /v1/images/edits (Bifrost) → Replicate /v1/predictions or deployment predictions.

## Parameter Mapping

| Bifrost / Request | Replicate input |
| - | - |
| input.images | Mapped to image_prompt, input_image, image, or input_images by model |
| input.prompt | prompt |
| params.n | number_of_images |
| params.output_format | output_format |
| params.quality | quality |
| params.background | background |
| params.seed | seed |
| params.negative_prompt | negative_prompt |
| params.num_inference_steps | num_inference_steps |
| params.extra_params | Merged into prediction input |
