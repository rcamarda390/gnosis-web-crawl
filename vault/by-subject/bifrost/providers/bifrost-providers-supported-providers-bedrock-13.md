---
title: "AWS Bedrock: Response Conversion"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: Response Conversion."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-12", "bifrost-providers-supported-providers-bedrock-14"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: Response Conversion.

## Response Conversion

* **Titan**: `embedding` → single embedding vector
* **Cohere**: Reuses Cohere response format with `embeddings` array
* `usage.inputTokens` → `usage.prompt_tokens`

***

## 5. Image Generation

Supported image generation models: **Titan Image Generator v1**, **Titan Image Generator v2**, **Nova Canvas v1**

## Request Conversion

| Parameter(Bifrost) | Transformation (Bedrock) |
| - | - |
| `prompt` | `textToImageParams.text` |
| `n` | `imageGenerationConfig.numberOfImages` |
| `negativePrompt` | `textToImageParams.negativeText` |
| `seed` | `imageGenerationConfig.seed` |
| `quality` | `imageGenerationConfig.quality` (see [Quality Mapping](#quality-mapping)) |
| `style` | `textToImageParams.style` |
| `size` | `imageGenerationConfig.width` & `imageGenerationConfig.height` |

### Quality Mapping

The `quality` parameter is automatically mapped to Bedrock's expected format:

| Input Value | Bedrock Value | Notes |
| - | - | - |
| `"low"` | `"standard"` | Mapped automatically |
| `"medium"` | `"standard"` | Mapped automatically |
| `"high"` | `"premium"` | Mapped automatically |
| `"default"` | `"standard"` | Passed through (case-insensitive) |
| `"premium"` | `"premium"` | Passed through (case-insensitive) |

## Response Conversion

| Parameter(Bedrock) | Transformation (Bifrost) |
| - | - |
| `images` | `data.b64_json` |

### Example Request

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/generations \
      -H "Content-Type: application/json" \
      -d '{
        "model": "bedrock/amazon.nova-canvas-v1:0",
        "prompt": "A futuristic cityscape with a flying car",
        "size": "1024x1024",
        "seed": 123,
        "negative_prompt": "bikes",
        "n": 2
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
        Provider: schemas.Bedrock,
        Model:    "amazon.nova-canvas-v1:0",
        Input: &schemas.ImageGenerationInput{
            Prompt: "A futuristic cityscape with a flying car",
        },
        Params: &schemas.ImageGenerationParameters{
            N: schemas.Ptr(2),
            Seed: schemas.Ptr(123),
            NegativePrompt: schemas.Ptr("bikes"),
            Quality: schemas.Ptr("auto"),
            Style: schemas.Ptr("natural"),
            Size: schemas.Ptr("1024x1024"),
        },
    })
    ```
  </Tab>
</Tabs>
