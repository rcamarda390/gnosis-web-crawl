---
title: "AWS Bedrock: 7. Image Variation (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: 7. Image Variation (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-17", "bifrost-providers-supported-providers-bedrock-19"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: 7. Image Variation (cont. 1).

## 7. Image Variation (cont. 1)

* **Task Type**: `taskType` is set to `"IMAGE_VARIATION"`
* **Image Conversion**: All images are converted to base64 strings:
  * Primary image: `Input.Image.Image` → base64 string → `imageVariationParams.images[0]`
  * Additional images: `ExtraParams["images"]` (stored as `[][]byte` by HTTP handler) → base64 strings → appended to `imageVariationParams.images[]`
* **Image Variation Parameters**:
  * `prompt` (via `ExtraParams["prompt"]`) → `imageVariationParams.text`
  * `negativeText` (via `ExtraParams["negativeText"]`) → `imageVariationParams.negativeText`
  * `similarityStrength` (via `ExtraParams["similarityStrength"]`) → `imageVariationParams.similarityStrength` (validated to range \[0.2, 1.0])
* **Image Generation Config**:
  * `n` → `imageGenerationConfig.numberOfImages`
  * `size` → `imageGenerationConfig.width` and `imageGenerationConfig.height` (parsed from `"WxH"` format)
  * `quality` (via `ExtraParams["quality"]`) → `imageGenerationConfig.quality` (see [Quality Mapping](#quality-mapping))
  * `cfgScale` (via `ExtraParams["cfgScale"]`) → `imageGenerationConfig.cfgScale`

**Response Conversion**

* Uses the same response structure as image generation: `BedrockImageGenerationResponse` → `BifrostImageGenerationResponse`
* Response includes:
  * `images[]`: Array of base64-encoded image variations
  * `error`: Error message (if present)

**Endpoint**: Same as image generation: `invoke` endpoint

**Streaming**: Image variation streaming is not supported by Bedrock.

***

## 8. Batch API

**Request formats**: `requests` array (CustomID + Params) or `input_file_id`

**Pagination**: Cursor-based with `afterId`, `beforeId`, `limit`

**Endpoints**:

* POST `/batch` - Create batch
* GET `/batch` - List batches
* GET `/batch/{batch_id}` - Retrieve batch
* POST `/batch/{batch_id}/cancel` - Cancel batch

**Response**: JSONL format with `{recordId, modelOutput: {...}}` or `{recordId, error: {...}}`

**Status mapping**:

| Bedrock Status | Bifrost Mapping |
| - | - |
| `Submitted`, `Validating` | `Validating` |
| `InProgress` | `InProgress` |
| `Completed` | `Completed` |
| `Failed`, `PartiallyCompleted` | `Failed` |
| `Stopping` | `Cancelling` |
| `Stopped` | `Cancelled` |
| `Expired` | `Expired` |

**Note**: RFC3339Nano timestamps converted to Unix timestamps, multi-key retry supported

***

## 9. Files API

<Note>
  S3-backed file operations. Files are stored in S3 buckets integrated with
  Bedrock.
</Note>

**Upload**: Multipart/form-data with `file` (required) and `filename` (optional)

**Field mapping**:

* `id` (file ID)
* `filename`
* `size_bytes` (from S3 object size)
* `created_at` (Unix timestamp from S3 LastModified)
* `mime_type` (derived from content or explicitly set)

**Endpoints**:

* POST `/v1/files` - Upload
* GET `/v1/files` - List (cursor pagination)
* GET `/v1/files/{file_id}` - Retrieve metadata
* DELETE `/v1/files/{file_id}` - Delete
* GET `/v1/files/{file_id}/content` - Download content

**Note**: File purpose always `"batch"`, status always `"processed"`

***

## 10. List Models

**Request**: GET `/v1/models` (no body)

**Field mapping**:

* `id` (model name with deployment prefix if applicable)
* `display_name` → `name`
* `created_at` (Unix timestamp)

**Pagination**: Token-based with `NextPageToken`, `FirstID`, `LastID`

**Filtering**:

* Region-based model filtering
* Deployment mapping from configuration
* Model allowlist support (`allowed_models` config)

**Multi-key support**: Results aggregated from all keys, filtered by the key-level `models` allowlist if configured

***

## 11. AWS Authentication & Configuration

Bifrost signs every Bedrock request with AWS Signature Version 4 (SigV4). Credentials are resolved in the following priority order, and STS AssumeRole can be layered on top of any of them.
