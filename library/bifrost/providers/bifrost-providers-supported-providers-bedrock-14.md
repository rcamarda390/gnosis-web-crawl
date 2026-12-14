---
title: "AWS Bedrock: Request Conversion"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Request Conversion."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-13.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-15.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Request Conversion.

## Request Conversion

| Parameter(Bifrost) | Transformation (Bedrock) |
| - | - |
| prompt | textToImageParams.text |
| n | imageGenerationConfig.numberOfImages |
| negativePrompt | textToImageParams.negativeText |
| seed | imageGenerationConfig.seed |
| quality | imageGenerationConfig.quality (see Quality Mapping) |
| style | textToImageParams.style |
| size | imageGenerationConfig.width & imageGenerationConfig.height |

### Quality Mapping

The quality parameter is automatically mapped to Bedrock's expected format:

| Input Value | Bedrock Value | Notes |
| - | - | - |
| "low" | "standard" | Mapped automatically |
| "medium" | "standard" | Mapped automatically |
| "high" | "premium" | Mapped automatically |
| "default" | "standard" | Passed through (case-insensitive) |
| "premium" | "premium" | Passed through (case-insensitive) |

## Response Conversion

| Parameter(Bedrock) | Transformation (Bifrost) |
| - | - |
| images | data.b64_json |

### Example Request

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/generations \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "bedrock/amazon.nova-canvas-v1:0",
>     "prompt": "A futuristic cityscape with a flying car",
>     "size": "1024x1024",
>     "seed": 123,
>     "negative_prompt": "bikes",
>     "n": 2
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
>     Provider: schemas.Bedrock,
>     Model:    "amazon.nova-canvas-v1:0",
>     Input: &schemas.ImageGenerationInput{
>         Prompt: "A futuristic cityscape with a flying car",
>     },
>     Params: &schemas.ImageGenerationParameters{
>         N: schemas.Ptr(2),
>         Seed: schemas.Ptr(123),
>         NegativePrompt: schemas.Ptr("bikes"),
>         Quality: schemas.Ptr("auto"),
>         Style: schemas.Ptr("natural"),
>         Size: schemas.Ptr("1024x1024"),
>     },
> })
> ```

## Stability AI models

Supported generation models: stability.stable-image-core-v1:1, stability.stable-image-ultra-v1:1

These models use a flat JSON body (not the nested Bedrock taskType structure). Bifrost detects them automatically - any model ID containing "stability." is converted via ToStabilityAIImageGenerationRequest.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| prompt | string | ✅ | Text description of the image |
| negative_prompt | string | ❌ | What to exclude |
| seed | int | ❌ | Reproducibility seed |
| aspect_ratio | string | ❌ | e.g. "16:9", "1:1", "21:9" - via aspect_ratio param or ExtraParams["aspect_ratio"] |
| output_format | string | ❌ | "png", "jpeg", "webp" - via output_format param |

### Example Request

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/generations \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "bedrock/us.stability.stable-image-ultra-v1:1",
>     "prompt": "A majestic mountain range at golden hour",
>     "negative_prompt": "blurry, low quality",
>     "aspect_ratio": "16:9",
>     "output_format": "png",
>     "seed": 42
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
>     Provider: schemas.Bedrock,
>     Model:    "us.stability.stable-image-ultra-v1:1",
>     Input: &schemas.ImageGenerationInput{
>         Prompt: "A majestic mountain range at golden hour",
>     },
>     Params: &schemas.ImageGenerationParameters{
>         NegativePrompt: schemas.Ptr("blurry, low quality"),
>         AspectRatio:    schemas.Ptr("16:9"),
>         OutputFormat:   schemas.Ptr("png"),
>         Seed:           schemas.Ptr(42),
>     },
> })
> ```
