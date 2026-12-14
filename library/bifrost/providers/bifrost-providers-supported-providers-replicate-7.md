---
title: "Replicate: Video Generation"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Replicate: Video Generation."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-6.md
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Replicate: Video Generation.

## Video Generation

### Generate (POST /v1/videos)

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Replicate model (owner/model or version ID) |
| prompt | string | ✅ | Text description of the video |
| input_reference | string | ❌ | Reference image (base64 data URL or URL) → mapped to image field; OpenAI-hosted models use input_reference |
| seconds | string | ❌ | Duration → duration |
| seed | int | ❌ | Seed for reproducibility |
| negative_prompt | string | ❌ | What to avoid |

Extra Params: Pass model-specific fields directly in the JSON body (unrecognized fields become extra_params and are flattened into the prediction input). webhook and webhook_events_filter are extracted automatically.

Response: [BifrostVideoGenerationResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/videos.go) - id, status, model, videos[]

Job Statuses: queued (starting) → in_progress (processing) → completed / failed

### Retrieve / Download

| Operation | Endpoint | Notes |
| - | - | - |
| Get status | GET /v1/videos/{id} | Maps to /v1/predictions/{id} |
| Download | GET /v1/videos/{id}/content | Downloads from the prediction output URL |

> [!NOTE]
>
> Video Delete, List, and Remix are not supported by Replicate.

## Reference Links

* [Replicate API Documentation](https://replicate.com/docs/topics/predictions/create-a-prediction)
* [Replicate Models](https://replicate.com/explore)
* [Bifrost Replicate Provider Source](https://github.com/maximhq/bifrost/tree/main/core/providers/replicate)
