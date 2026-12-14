---
title: "OpenAI: 9. Image Variation"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAI: 9. Image Variation."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-9.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-11.md
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAI: 9. Image Variation.

## 9. Image Variation

> [!WARNING]
>
> Requests use multipart/form-data, not JSON.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier |
| image | binary | ✅ | Image file to create variations from (multipart form-data) |
| n | int | ❌ | Number of images to generate (1-10) |
| size | string | ❌ | Image size: "256x256", "512x512", "1024x1024", "1792x1024", "1024x1792", "1536x1024", "1024x1536", "auto" |
| response_format | string | ❌ | Response format: "url" or "b64_json" |
| user | string | ❌ | User identifier |

Request Conversion

* Model & Input: bifrostReq.Model → req.Model, bifrostReq.Input.Image.Image → req.Input.Image.Image
* Parameters: All fields from bifrostReq.Params (ImageVariationParameters) are embedded directly into the OpenAI request struct via struct embedding. No field mapping or transformation is performed.
* Multipart Form Data: The request is serialized as multipart/form-data:
  * Model: Written as form field (model)
  * Image: The image is written as an image field with proper MIME type detection (image/jpeg, image/webp, image/png) and Content-Type headers. If MIME type cannot be detected, defaults to image/png
  * Optional Parameters: All optional parameters (n, size, response_format, user) are written as form fields
  * Integer Conversion: Integer field (n) is converted to string using strconv.Itoa
* Multiple Images: Additional images beyond the first one (if present in ExtraParams["images"]) are stored in ExtraParams but only the first image is sent to OpenAI (OpenAI API only supports single image input)

Response Conversion

* Non-streaming: OpenAI responses are unmarshaled directly into BifrostImageVariationResponse (which is a type alias for BifrostImageGenerationResponse). All fields are passed through as-is.
* Streaming: Not supported for image variation requests.

Endpoint: /v1/images/variations

## 10. Files API

## Upload

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| file | binary | ✅ | File to upload (multipart form-data) |
| purpose | string | ✅ | batch, fine-tune, or assistants |
| filename | string | ❌ | Custom filename (defaults to file.jsonl) |

Response: [FileObject](https://github.com/maximhq/bifrost/blob/main/core/schemas/files.go#L40) with id, bytes, created_at, filename, purpose, status ([docs](https://platform.openai.com/docs/api-reference/files/create))

## List Files

Query Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| purpose | string | ❌ | Filter by purpose |
| limit | int | ❌ | Results per page |
| after | string | ❌ | Pagination cursor |
| order | string | ❌ | asc or desc |

Cursor-based pagination with has_more flag.

## Retrieve / Delete / Content

Operations:

* GET /v1/files/{file_id} - Retrieve file metadata
* DELETE /v1/files/{file_id} - Delete file
* GET /v1/files/{file_id}/content - Download file content

## 11. Batch API

## Create Batch

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| input_file_id | string | Conditional | File ID OR requests array (not both) |
| requests | [array](https://github.com/maximhq/bifrost/blob/main/core/schemas/batch.go#L75) | Conditional | [BatchRequestItem](https://github.com/maximhq/bifrost/blob/main/core/schemas/batch.go#L31) objects (converted to JSONL) |
| endpoint | string | ✅ | Target endpoint (e.g., /v1/chat/completions) |
| completion_window | string | ❌ | 24h (default) |
| metadata | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/batch.go#L89) | ❌ | Custom metadata |

Response: [BifrostBatchCreateResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/batch.go#L91) with id, endpoint, input_file_id, status, created_at, request_counts ([docs](https://platform.openai.com/docs/api-reference/batch/create)). Statuses: [BatchStatus](https://github.com/maximhq/bifrost/blob/main/core/schemas/batch.go#L5) (validating, failed, in\_progress, finalizing, completed, expired, cancelling, cancelled)
