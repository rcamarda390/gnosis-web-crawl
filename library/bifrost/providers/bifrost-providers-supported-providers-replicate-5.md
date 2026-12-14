---
title: "Replicate: Field Mapping by Model"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Replicate: Field Mapping by Model."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-6.md
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Replicate: Field Mapping by Model.

## Field Mapping by Model

Input images are mapped to the same fields as in Image Generation:

| Field | Models |
| - | - |
| image_prompt | black-forest-labs/flux-1.1-pro, black-forest-labs/flux-1.1-pro-ultra, black-forest-labs/flux-pro, black-forest-labs/flux-1.1-pro-ultra-finetuned |
| input_image | black-forest-labs/flux-kontext-pro, black-forest-labs/flux-kontext-max, black-forest-labs/flux-kontext-dev |
| image | black-forest-labs/flux-dev, black-forest-labs/flux-fill-pro, black-forest-labs/flux-dev-lora, black-forest-labs/flux-krea-dev |
| input_images | All other models (default) |

> [!NOTE]
>
> For single-image fields (image_prompt, input_image, image), only the first image from input.images is used.

## Example

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST 'http://localhost:8080/v1/images/edits' \
> --form 'model="replicate/black-forest-labs/flux-fill-pro"' \
> --form 'image[]=@"image.png"' \
> --form 'prompt="Replace the sky with a starry night"' \
> --form 'mask=@"mask.png"'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ImageEditRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageEditRequest{
>     Provider: schemas.Replicate,
>     Model:    "black-forest-labs/flux-fill-pro",
>     Input: &schemas.ImageEditInput{
>         Prompt: "Replace the sky with a starry night",
>         Images: []schemas.ImageInput{
>             { Image: imageBytes },
>         },
>     },
> })
> ```

## Response

Same as Image Generation: single URL → data[0].url, array of URLs → data[i].url, or data URIs. Response shape is BifrostImageGenerationResponse with data[].url or data[].b64_json.

## Streaming

Image edit streaming is supported. Events use the same prediction log stream as image generation:

* Partial chunks: type: "image_edit.partial_image" with b64_json (or data URI) until completion.
* Completed: type: "image_edit.completed" with final image and usage.

Use Prefer: wait for sync behavior or rely on polling (async) like other Replicate predictions.

## 6. Files API

Replicate's Files API supports uploading, listing, and managing files for use in predictions.

## Upload

Request: Multipart form-data

| Field | Type | Required | Notes |
| - | - | - | - |
| file | binary | ✅ | File content |
| filename | string | ❌ | Custom filename |
| content_type | string | ❌ | MIME type (auto-detected from extension) |

Example:

```bash theme={null}
curl -X POST http://localhost:8080/v1/files \
  -H "Authorization: Bearer $API_KEY" \
  -F "file=@document.pdf" \
  -F "filename=my-document.pdf"
```

Response:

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

## List Files

Query Parameters:

| Parameter | Type | Notes |
| - | - | - |
| limit | int | Results per page |
| after | string | Pagination cursor |

Example:

```bash theme={null}
curl -X GET "http://localhost:8080/v1/files?limit=20" \
  -H "Authorization: Bearer $API_KEY"
```

Pagination: Uses cursor-based pagination with next URL in response. Bifrost serializes this into the after cursor.

## Retrieve / Delete

Operations:

* GET /v1/files/{file_id} - Retrieve file metadata
* DELETE /v1/files/{file_id} - Delete file

## File Content Download

> [!WARNING]
>
> Replicate requires signed download URLs with owner, expiry, and signature parameters.

Required Parameters in ExtraParams:

| Parameter | Type | Description |
| - | - | - |
| owner | string | File owner username |
| expiry | int64 | Unix timestamp for expiration |
| signature | string | Base64-encoded HMAC-SHA256 signature |

Signature Format: HMAC-SHA256 of "{owner} {file_id} {expiry}" using Files API signing secret

Example:

```bash theme={null}
curl -X POST http://localhost:8080/v1/files/file_abc123/content \
  -H "Content-Type: application/json" \
  -d '{
    "owner": "my-username",
    "expiry": 1735689600,
    "signature": "base64-encoded-signature"
  }'
```
