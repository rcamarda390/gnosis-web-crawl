---
title: "OpenAI: 7. Image Generation (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenAI: 7. Image Generation (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-openai", "bifrost-providers-supported-providers-openai-7", "bifrost-providers-supported-providers-openai-9"]
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenAI: 7. Image Generation (cont. 1).

## 7. Image Generation (cont. 1)

  * `image_generation.partial_image`: Intermediate image chunks with `b64_json` data
  * `image_generation.completed`: Final chunk for each image with usage information
  * `error`: Error events

  Each chunk includes:

  * `type`: Event type
  * `sequence_number`: Sequence number of the chunk
  * `partial_image_index`: Image index (0-N) for partial images
  * `b64_json`: Base64-encoded image data (pointer, may be nil)
  * `usage`: Token usage (only in completed events)
  * `created_at`, `size`, `quality`, `background`, `output_format`: Additional metadata

  Bifrost converts these to `BifrostImageGenerationStreamResponse` chunks with:

  * Per-image `chunkIndex` tracking for proper ordering within each image
  * `Index` field indicating which image (0-N) the chunk belongs to
  * `PartialImageIndex` set only for partial images (not completed events)
  * Usage information attached to completed chunks
  * Latency tracking per chunk

**Endpoint**: `/v1/images/generations`

***

## 8. Image Edit

<Warning>
  Requests use **multipart/form-data**, not JSON.
</Warning>

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Model identifier |
| `prompt` | string | ✅ | Text description of the edit |
| `image[]` | binary | ✅ | Image file(s) to edit (multipart form-data, supports multiple images) |
| `mask` | binary | ❌ | Mask image file (multipart form-data) |
| `n` | int | ❌ | Number of images to generate (1-10) |
| `size` | string | ❌ | Image size: `"256x256"`, `"512x512"`, `"1024x1024"`, `"1536x1024"`, `"1024x1536"`, `"auto"` |
| `quality` | string | ❌ | Image quality: `"auto"`, `"high"`, `"medium"`, `"low"`, `"standard"` |
| `response_format` | string | ❌ | Response format: `"url"` or `"b64_json"` |
| `background` | string | ❌ | Background: `"transparent"`, `"opaque"`, `"auto"` |
| `input_fidelity` | string | ❌ | Input fidelity: `"low"`, `"high"` |
| `partial_images` | int | ❌ | Number of partial images (0-3) |
| `output_format` | string | ❌ | Output format: `"png"`, `"webp"`, `"jpeg"` |
| `output_compression` | int | ❌ | Compression level (0-100%) |
| `user` | string | ❌ | User identifier |
| `stream` | bool | ❌ | Enable streaming response |

***

**Request Conversion**

## 8. Image Edit (cont. 1)

* **Model & Input**: `bifrostReq.Model` → `req.Model`, `bifrostReq.Input.Images` → `req.Input.Images`, `bifrostReq.Input.Prompt` → `req.Input.Prompt`
* **Parameters**: All fields from `bifrostReq.Params` (`ImageEditParameters`) are embedded directly into the OpenAI request struct via struct embedding. No field mapping or transformation is performed.
* **Multipart Form Data**: The request is serialized as `multipart/form-data`:
  * **Model & Prompt**: Written as form fields (`model`, `prompt`)
  * **Images**: Each image in `Input.Images` is written as a separate `image[]` field with proper MIME type detection (`image/jpeg`, `image/webp`, `image/png`) and Content-Type headers
  * **Mask**: If present, written as a `mask` field with MIME type detection and appropriate filename (`mask.png`, `mask.jpg`, `mask.webp`)
  * **Optional Parameters**: All optional parameters (`n`, `size`, `quality`, `response_format`, `background`, `input_fidelity`, `partial_images`, `output_format`, `output_compression`, `user`) are written as form fields
  * **Integer Conversion**: Integer fields (`n`, `partial_images`, `output_compression`) are converted to strings using `strconv.Itoa`
  * **Streaming**: When streaming is requested, `stream: "true"` is written as a form field

**Response Conversion**

* **Non-streaming**: OpenAI responses are unmarshaled directly into `BifrostImageGenerationResponse` since Bifrost's response schema is a superset of OpenAI's format. All fields are passed through as-is.
* **Streaming**: OpenAI streaming responses use Server-Sent Events (SSE) format with event types:

  * `image_edit.partial_image`: Intermediate image chunks with `b64_json` data
  * `image_edit.completed`: Final chunk for each image with usage information
  * `error`: Error events

  Each chunk includes:
