---
title: "Replicate: 5. Image Edit"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Replicate: 5. Image Edit."
relates_to: ["bifrost-providers-supported-providers-replicate", "bifrost-providers-supported-providers-replicate-4", "bifrost-providers-supported-providers-replicate-6"]
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Replicate: 5. Image Edit.

## 5. Image Edit

Image edit runs as a prediction like image generation. You send one or more input images plus a prompt; the model returns edited image(s). The same **input image field mapping** as Image Generation applies (see [Field Mapping by Model](#field-mapping-by-model-1) below).

**Endpoint**: `/v1/images/edits` (Bifrost) → Replicate `/v1/predictions` or deployment predictions.

## Parameter Mapping

| Bifrost / Request | Replicate input |
| - | - |
| `input.images` | Mapped to `image_prompt`, `input_image`, `image`, or `input_images` by model |
| `input.prompt` | `prompt` |
| `params.n` | `number_of_images` |
| `params.output_format` | `output_format` |
| `params.quality` | `quality` |
| `params.background` | `background` |
| `params.seed` | `seed` |
| `params.negative_prompt` | `negative_prompt` |
| `params.num_inference_steps` | `num_inference_steps` |
| `params.extra_params` | Merged into prediction input |

## Field Mapping by Model

Input images are mapped to the same fields as in [Image Generation](#field-mapping-by-model):

| Field | Models |
| - | - |
| `image_prompt` | `black-forest-labs/flux-1.1-pro`, `black-forest-labs/flux-1.1-pro-ultra`, `black-forest-labs/flux-pro`, `black-forest-labs/flux-1.1-pro-ultra-finetuned` |
| `input_image` | `black-forest-labs/flux-kontext-pro`, `black-forest-labs/flux-kontext-max`, `black-forest-labs/flux-kontext-dev` |
| `image` | `black-forest-labs/flux-dev`, `black-forest-labs/flux-fill-pro`, `black-forest-labs/flux-dev-lora`, `black-forest-labs/flux-krea-dev` |
| `input_images` | All other models (default) |

<Note>
  For single-image fields (`image_prompt`, `input_image`, `image`), only the first image from `input.images` is used.
</Note>

## Example

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST 'http://localhost:8080/v1/images/edits' \
    --form 'model="replicate/black-forest-labs/flux-fill-pro"' \
    --form 'image[]=@"image.png"' \
    --form 'prompt="Replace the sky with a starry night"' \
    --form 'mask=@"mask.png"'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ImageEditRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageEditRequest{
        Provider: schemas.Replicate,
        Model:    "black-forest-labs/flux-fill-pro",
        Input: &schemas.ImageEditInput{
            Prompt: "Replace the sky with a starry night",
            Images: []schemas.ImageInput{
                { Image: imageBytes },
            },
        },
    })
    ```
  </Tab>
</Tabs>

## Response

Same as Image Generation: single URL → `data[0].url`, array of URLs → `data[i].url`, or data URIs. Response shape is `BifrostImageGenerationResponse` with `data[].url` or `data[].b64_json`.

## Streaming

Image edit streaming is supported. Events use the same prediction log stream as image generation:

* **Partial chunks**: `type: "image_edit.partial_image"` with `b64_json` (or data URI) until completion.
* **Completed**: `type: "image_edit.completed"` with final image and usage.

Use `Prefer: wait` for sync behavior or rely on polling (async) like other Replicate predictions.

***

## 6. Files API

Replicate's Files API supports uploading, listing, and managing files for use in predictions.

## Upload

**Request**: Multipart form-data

| Field | Type | Required | Notes |
| - | - | - | - |
| `file` | binary | ✅ | File content |
| `filename` | string | ❌ | Custom filename |
| `content_type` | string | ❌ | MIME type (auto-detected from extension) |

**Example:**

```bash theme={null}
curl -X POST http://localhost:8080/v1/files \
  -H "Authorization: Bearer $API_KEY" \
  -F "file=@document.pdf" \
  -F "filename=my-document.pdf"
```

**Response:**

```json theme={null}
{
  "id": "file_abc123",
  "object": "file",
  "bytes": 12345,
  "created_at": 1234567890,
  "filename": "my-document.pdf",
  "purpose": "batch",
  "status": "processed"
}
```
