---
title: "OpenAI: 8. Image Edit (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenAI: 8. Image Edit (cont. 2)."
relates_to: ["bifrost-providers-supported-providers-openai", "bifrost-providers-supported-providers-openai-8", "bifrost-providers-supported-providers-openai-10"]
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenAI: 8. Image Edit (cont. 2).

## 8. Image Edit (cont. 2)

  * `type`: Event type (`image_edit.partial_image` or `image_edit.completed`)
  * `sequence_number`: Sequence number of the chunk
  * `partial_image_index`: Image index (0-N) for partial images
  * `b64_json`: Base64-encoded image data (pointer, may be nil)
  * `usage`: Token usage (only in completed events)

  Bifrost converts these to `BifrostImageGenerationStreamResponse` chunks with:

  * Per-image `chunkIndex` tracking for proper ordering within each image
  * `Index` field indicating which image (0-N) the chunk belongs to
  * `PartialImageIndex` set only for partial images (not completed events)
  * Usage information attached to completed chunks
  * Latency tracking per chunk
  * Robust handling of interleaved chunks using incomplete image tracking

**Endpoint**: `/v1/images/edits`

***

## 9. Image Variation

<Warning>
  Requests use **multipart/form-data**, not JSON.
</Warning>

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Model identifier |
| `image` | binary | ✅ | Image file to create variations from (multipart form-data) |
| `n` | int | ❌ | Number of images to generate (1-10) |
| `size` | string | ❌ | Image size: `"256x256"`, `"512x512"`, `"1024x1024"`, `"1792x1024"`, `"1024x1792"`, `"1536x1024"`, `"1024x1536"`, `"auto"` |
| `response_format` | string | ❌ | Response format: `"url"` or `"b64_json"` |
| `user` | string | ❌ | User identifier |

***

**Request Conversion**

* **Model & Input**: `bifrostReq.Model` → `req.Model`, `bifrostReq.Input.Image.Image` → `req.Input.Image.Image`
* **Parameters**: All fields from `bifrostReq.Params` (`ImageVariationParameters`) are embedded directly into the OpenAI request struct via struct embedding. No field mapping or transformation is performed.
* **Multipart Form Data**: The request is serialized as `multipart/form-data`:
  * **Model**: Written as form field (`model`)
  * **Image**: The image is written as an `image` field with proper MIME type detection (`image/jpeg`, `image/webp`, `image/png`) and Content-Type headers. If MIME type cannot be detected, defaults to `image/png`
  * **Optional Parameters**: All optional parameters (`n`, `size`, `response_format`, `user`) are written as form fields
  * **Integer Conversion**: Integer field (`n`) is converted to string using `strconv.Itoa`
* **Multiple Images**: Additional images beyond the first one (if present in `ExtraParams["images"]`) are stored in `ExtraParams` but only the first image is sent to OpenAI (OpenAI API only supports single image input)

**Response Conversion**

## 9. Image Variation (cont. 1)

* **Non-streaming**: OpenAI responses are unmarshaled directly into `BifrostImageVariationResponse` (which is a type alias for `BifrostImageGenerationResponse`). All fields are passed through as-is.
* **Streaming**: Not supported for image variation requests.

**Endpoint**: `/v1/images/variations`

***

## 10. Files API

## Upload

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `file` | binary | ✅ | File to upload (multipart form-data) |
| `purpose` | string | ✅ | batch, fine-tune, or assistants |
| `filename` | string | ❌ | Custom filename (defaults to file.jsonl) |

Response: [`FileObject`](https://github.com/maximhq/bifrost/blob/main/core/schemas/files.go#L40) with `id`, `bytes`, `created_at`, `filename`, `purpose`, `status` ([docs](https://platform.openai.com/docs/api-reference/files/create))

## List Files

**Query Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `purpose` | string | ❌ | Filter by purpose |
| `limit` | int | ❌ | Results per page |
| `after` | string | ❌ | Pagination cursor |
| `order` | string | ❌ | asc or desc |

Cursor-based pagination with `has_more` flag.

## Retrieve / Delete / Content

Operations:

* GET `/v1/files/{file_id}` - Retrieve file metadata
* DELETE `/v1/files/{file_id}` - Delete file
* GET `/v1/files/{file_id}/content` - Download file content

***

## 11. Batch API
