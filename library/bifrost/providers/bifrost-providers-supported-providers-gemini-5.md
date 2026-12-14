---
title: "Google Gemini: 5. Embeddings"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Google Gemini: 5. Embeddings."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-6.md
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Google Gemini: 5. Embeddings.

## 5. Embeddings

> [!NOTE]
>
> Supports text and multimodal embeddings (text, image, audio, video, and PDF via file parts). Multiple input items are sent as a batch — each item maps to a separate entry in requests[].

Request Parameters:

* input → ToGeminiEmbeddingRequest maps each EmbeddingInputItem.Content to a separate requests[] entry (batch). Each content's parts map to content.parts[].
* dimensions → outputDimensionality
* Extra task type and title via extra_params

Response Mapping:

* embeddings[].values → Bifrost embedding array
* metadata.billableCharacterCount → Usage prompt tokens (fallback)
* Token counts extracted from usage metadata

## 6. Batch API

Request formats: Inline requests array or file-based input

Pagination: Token-based with pageToken

Endpoints:

* POST /v1beta/batchJobs - Create
* GET /v1beta/batchJobs?pageSize={limit}&pageToken={token} - List
* GET /v1beta/batchJobs/{batch_id} - Retrieve
* POST /v1beta/batchJobs/{batch_id}:cancel - Cancel

Response Structure:

* Status mapping: BATCH_STATE_PENDING/BATCH_STATE_RUNNING → in_progress, BATCH_STATE_SUCCEEDED → completed, BATCH_STATE_FAILED → failed, BATCH_STATE_CANCELLING → cancelling, BATCH_STATE_CANCELLED → cancelled, BATCH_STATE_EXPIRED → expired
* Inline responses: Array in dest.inlinedResponses
* File-based responses: JSONL file in dest.fileName

Note: RFC3339 timestamps converted to Unix timestamps

## 7. Files API

> [!NOTE]
>
> Supports file upload for batch processing and multimodal requests.

Upload: Multipart/form-data with file (binary) and filename (optional)

Field mapping:

* name → id
* displayName → filename
* sizeBytes → size_bytes
* mimeType → content_type
* createTime (RFC3339) → Converted to Unix timestamp

Endpoints:

* POST /upload/storage/v1beta/files - Upload
* GET /v1beta/files?limit={limit}&pageToken={token} (cursor pagination)
* GET /v1beta/files/{file_id} - Retrieve
* DELETE /v1beta/files/{file_id} - Delete
* GET /v1beta/files/{file_id}/content - Download

## 8. Image Generation

Gemini supports two image generation formats depending on the model:

1. Standard Gemini Format: Uses the /v1beta/models/{model}:generateContent endpoint
2. Imagen Format: Uses the /v1beta/models/{model}:predict endpoint for Imagen models (detected automatically)

## Parameter Mapping

| Parameter | Transformation |
| - | - |
| prompt | Text description of the image to generate |
| n | Number of images (mapped to sampleCount for Imagen, candidateCount for Gemini) |
| size | Image size in WxH format (e.g., "1024x1024"). Converted to Imagen's imageSize + aspectRatio format |
| output_format | Output format: "png", "jpeg", "webp". Converted to MIME type for Imagen |
| seed | Seed for reproducible generation (passed directly) |
| negative_prompt | Negative prompt (passed directly) |
