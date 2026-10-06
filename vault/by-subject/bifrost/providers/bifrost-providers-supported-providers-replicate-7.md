---
title: "Replicate: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Replicate: Caveats."
relates_to: ["bifrost-providers-supported-providers-replicate", "bifrost-providers-supported-providers-replicate-6"]
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Replicate: Caveats.

## Caveats

<Accordion title="System Prompt Field Support">
  **Severity**: Medium
  **Behavior**: Not all models support `system_prompt` field. For unsupported models, system prompt is prepended to conversation prompt.
  **Impact**: Prompt structure differs between models
  **Models Affected**: `meta/meta-llama-3-8b`, `meta/llama-2-70b`, `openai/gpt-oss-20b`, `openai/o1-mini`, `xai/grok-4`, and all `deepseek-ai/deepseek*` models
</Accordion>

<Accordion title="Input Image Field Mapping">
  **Severity**: Medium
  **Behavior**: Different models expect input images in different fields (`image_prompt`, `input_image`, `image`, `input_images`)
  **Impact**: Bifrost automatically maps to correct field based on model
  **Models Affected**: Flux family models (see Input Image Field Mapping table)
</Accordion>

<Accordion title="Image Content in Chat">
  **Severity**: Low
  **Behavior**: Only non-base64 image URLs from message content blocks are extracted to `image_input`
  **Impact**: Base64-encoded images in messages are ignored
</Accordion>

<Accordion title="Model-Specific Parameters">
  **Severity**: Medium
  **Behavior**: Each model has unique input schema; standard parameters may not work for all models
  **Impact**: Requires checking model documentation for available parameters
  **Mitigation**: Use `extra_params` for model-specific fields
</Accordion>

***

## Video Generation

### Generate (`POST /v1/videos`)

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Replicate model (owner/model or version ID) |
| `prompt` | string | ✅ | Text description of the video |
| `input_reference` | string | ❌ | Reference image (base64 data URL or URL) → mapped to `image` field; OpenAI-hosted models use `input_reference` |
| `seconds` | string | ❌ | Duration → `duration` |
| `seed` | int | ❌ | Seed for reproducibility |
| `negative_prompt` | string | ❌ | What to avoid |

**Extra Params**: Pass model-specific fields directly in the JSON body (unrecognized fields become `extra_params` and are flattened into the prediction input). `webhook` and `webhook_events_filter` are extracted automatically.

**Response**: [`BifrostVideoGenerationResponse`](https://github.com/maximhq/bifrost/blob/main/core/schemas/videos.go) - `id`, `status`, `model`, `videos[]`

**Job Statuses**: `queued` (starting) → `in_progress` (processing) → `completed` / `failed`

### Retrieve / Download

| Operation | Endpoint | Notes |
| - | - | - |
| Get status | `GET /v1/videos/{id}` | Maps to `/v1/predictions/{id}` |
| Download | `GET /v1/videos/{id}/content` | Downloads from the prediction output URL |

<Note>
  Video Delete, List, and Remix are not supported by Replicate.
</Note>

***

## Reference Links

* [Replicate API Documentation](https://replicate.com/docs/topics/predictions/create-a-prediction)
* [Replicate Models](https://replicate.com/explore)
* [Bifrost Replicate Provider Source](https://github.com/maximhq/bifrost/tree/main/core/providers/replicate)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
