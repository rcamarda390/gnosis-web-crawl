---
title: "Replicate: 3. Text Completions (Legacy)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Replicate: 3. Text Completions (Legacy)."
relates_to: ["bifrost-providers-supported-providers-replicate", "bifrost-providers-supported-providers-replicate-3", "bifrost-providers-supported-providers-replicate-5"]
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Replicate: 3. Text Completions (Legacy).

## 3. Text Completions (Legacy)

### Conversion

* **Prompt array**: Joined with newlines into single `prompt` field
* **top\_k**: Pass via `extra_params` (model-specific)

### Example

```bash theme={null}
curl -X POST http://localhost:8080/v1/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "replicate/meta/llama-2-7b",
    "prompt": "Once upon a time",
    "max_tokens": 100,
    "temperature": 0.8,
    "top_k": 40
  }'
```

## Response

Same conversion as chat completions: output string/array → `choices[0].text`, with usage metrics from prediction metrics.

***

## Parameter Mapping

```json theme={null}
{
  "prompt": "prompt",
  "n": "number_of_images",
  "aspect_ratio": "aspect_ratio",
  "resolution": "resolution",
  "output_format": "output_format",
  "quality": "quality",
  "background": "background",
  "seed": "seed",
  "negative_prompt": "negative_prompt",
  "num_inference_steps": "num_inference_steps",
  "input_images": "input_images"
}
```

## Input Image Field Mapping

**Important**: Different Replicate models expect input images in different fields. Bifrost automatically maps `input_images` to the correct field based on the model.

**Field Mapping by Model:**

| Field | Models |
| - | - |
| `image_prompt` | `black-forest-labs/flux-1.1-pro`<br />`black-forest-labs/flux-1.1-pro-ultra`<br />`black-forest-labs/flux-pro`<br />`black-forest-labs/flux-1.1-pro-ultra-finetuned` |
| `input_image` | `black-forest-labs/flux-kontext-pro`<br />`black-forest-labs/flux-kontext-max`<br />`black-forest-labs/flux-kontext-dev` |
| `image` | `black-forest-labs/flux-dev`<br />`black-forest-labs/flux-fill-pro`<br />`black-forest-labs/flux-dev-lora`<br />`black-forest-labs/flux-krea-dev` |
| `input_images` | All other models (default) |

<Note>
  For models that expect a single image field (`image_prompt`, `input_image`, `image`), only the first image from the `input_images` array is used.
</Note>

## Example

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/generations \
      -H "Content-Type: application/json" \
      -d '{
        "model": "replicate/black-forest-labs/flux-schnell",
        "prompt": "A serene mountain landscape at sunset",
        "aspect_ratio": "16:9",
        "output_format": "webp",
        "num_inference_steps": 4,
        "seed": 42
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
        Provider: schemas.Replicate,
        Model:    "black-forest-labs/flux-schnell",
        Input: &schemas.ImageGenerationInput{
            Prompt: "A serene mountain landscape at sunset",
        },
        Params: &schemas.ImageGenerationParameters{
            AspectRatio: schemas.Ptr("16:9"),
            OutputFormat: schemas.Ptr("webp"),
            NumInferenceSteps: schemas.Ptr(4),
            Seed: schemas.Ptr(42),
        },
    })
    ```
  </Tab>
</Tabs>

## Response Conversion

Replicate output can be:

* **Single URL**: String → `data[0].url`
* **Multiple URLs**: Array → `data[i].url` for each image
* **Data URIs**: Base64-encoded images in data URI format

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

**SSE Events:**

* `output`: Data URI chunk (partial image)
* `done`: Final completion with reason
* `error`: Error details

**Flow:**

1. Each `output` event contains a complete data URI (e.g., `data:image/webp;base64,...`)
2. Progressive refinement shows generation progress
3. `done` event signals completion with final image
4. Each chunk includes `Index`, `ChunkIndex`, and `B64JSON` fields

***
