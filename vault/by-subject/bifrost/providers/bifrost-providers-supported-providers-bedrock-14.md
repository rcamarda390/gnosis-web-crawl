---
title: "AWS Bedrock: Stability AI models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: Stability AI models."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-13", "bifrost-providers-supported-providers-bedrock-15"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: Stability AI models.

## Stability AI models

Supported generation models: **`stability.stable-image-core-v1:1`**, **`stability.stable-image-ultra-v1:1`**

These models use a flat JSON body (not the nested Bedrock `taskType` structure). Bifrost detects them automatically - any model ID containing `"stability."` is converted via `ToStabilityAIImageGenerationRequest`.

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `prompt` | string | ✅ | Text description of the image |
| `negative_prompt` | string | ❌ | What to exclude |
| `seed` | int | ❌ | Reproducibility seed |
| `aspect_ratio` | string | ❌ | e.g. `"16:9"`, `"1:1"`, `"21:9"` - via `aspect_ratio` param or `ExtraParams["aspect_ratio"]` |
| `output_format` | string | ❌ | `"png"`, `"jpeg"`, `"webp"` - via `output_format` param |

### Example Request

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/generations \
      -H "Content-Type: application/json" \
      -d '{
        "model": "bedrock/us.stability.stable-image-ultra-v1:1",
        "prompt": "A majestic mountain range at golden hour",
        "negative_prompt": "blurry, low quality",
        "aspect_ratio": "16:9",
        "output_format": "png",
        "seed": 42
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
        Provider: schemas.Bedrock,
        Model:    "us.stability.stable-image-ultra-v1:1",
        Input: &schemas.ImageGenerationInput{
            Prompt: "A majestic mountain range at golden hour",
        },
        Params: &schemas.ImageGenerationParameters{
            NegativePrompt: schemas.Ptr("blurry, low quality"),
            AspectRatio:    schemas.Ptr("16:9"),
            OutputFormat:   schemas.Ptr("png"),
            Seed:           schemas.Ptr(42),
        },
    })
    ```
  </Tab>
</Tabs>

***

## 6. Image Edit

<Warning>Requests use **multipart/form-data**, not JSON.</Warning>

Supported image edit models: **Titan Image Generator v1**, **Titan Image Generator v2**, **Nova Canvas v1**

Bedrock supports three image edit task types: **INPAINTING**, **OUTPAINTING**, and **BACKGROUND\_REMOVAL**. The `type` field is required and must be one of these values.

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Model identifier (must be Titan or Nova Canvas model) |
| `type` | string | ✅ | Edit type: `"inpainting"`, `"outpainting"`, or `"background_removal"` |
| `prompt` | string | ❌ | Text description of the edit (required for inpainting/outpainting) |
| `image[]` | binary | ✅ | Image file(s) to edit (only first image used) |
| `mask` | binary | ❌ | Mask image file (for inpainting/outpainting) |
| `n` | int | ❌ | Number of images to generate (1-10, for inpainting/outpainting only) |
| `size` | string | ❌ | Image size: `"WxH"` format (e.g., `"1024x1024"`, for inpainting/outpainting only) |
| `quality` | string | ❌ | Image quality (for inpainting/outpainting only). See [Quality Mapping](#quality-mapping) for supported values. |
| `cfgScale` | float | ❌ | CFG scale (via `ExtraParams["cfgScale"]`, for inpainting/outpainting only) |
| `negative_text` | string | ❌ | Negative prompt (via `ExtraParams["negative_text"]`, for inpainting/outpainting only) |
| `mask_prompt` | string | ❌ | Mask prompt (via `ExtraParams["mask_prompt"]`, for inpainting/outpainting only) |
| `return_mask` | bool | ❌ | Return mask in response (via `ExtraParams["return_mask"]`, for inpainting/outpainting only) |
| `outpainting_mode` | string | ❌ | Outpainting mode (via `ExtraParams["outpainting_mode"]`, outpainting only): `"DEFAULT"` or `"PRECISE"` |

***

**Request Conversion**
