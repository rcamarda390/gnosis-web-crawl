---
title: "Google Gemini: Extra Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Gemini: Extra Parameters."
relates_to: ["bifrost-providers-supported-providers-gemini", "bifrost-providers-supported-providers-gemini-4", "bifrost-providers-supported-providers-gemini-6"]
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Gemini: Extra Parameters.

## Extra Parameters

Safety settings and caching can be configured:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/audio/transcriptions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gemini/gemini-2.0-flash",
        "file": "<binary-audio-data>",
        "prompt": "Transcribe this audio in the original language."
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.TranscriptionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostTranscriptionRequest{
        Provider: schemas.Gemini,
        Model:    "gemini-2.0-flash",
        Input: &schemas.TranscriptionInput{
            File: audioBytes,
        },
        Params: &schemas.TranscriptionParameters{
            Prompt: schemas.Ptr("Transcribe this audio."),
            ExtraParams: map[string]interface{}{
                "safety_settings": [...],
            },
        },
    })
    ```
  </Tab>
</Tabs>

## Response Conversion

* Transcribed text extracted from `candidates[0].content.parts[].text`
* `task` set to `"transcribe"`
* Usage metadata mapped:
  * `promptTokenCount` → `input_tokens`
  * `candidatesTokenCount` → `output_tokens`
  * `totalTokenCount` → `total_tokens`

***

## 5. Embeddings

<Note>
  Supports both single text and batch text embeddings via batch requests.
</Note>

**Request Parameters**:

* `input` → `requests[0].content.parts[0].text` (single text joins arrays with space)
* `dimensions` → `outputDimensionality`
* Extra task type and title via `extra_params`

**Response Mapping**:

* `embeddings[].values` → Bifrost embedding array
* `metadata.billableCharacterCount` → Usage prompt tokens (fallback)
* Token counts extracted from usage metadata

***

## 6. Batch API

**Request formats**: Inline requests array or file-based input

**Pagination**: Token-based with `pageToken`

**Endpoints**:

* POST `/v1beta/batchJobs` - Create
* GET `/v1beta/batchJobs?pageSize={limit}&pageToken={token}` - List
* GET `/v1beta/batchJobs/{batch_id}` - Retrieve
* POST `/v1beta/batchJobs/{batch_id}:cancel` - Cancel

**Response Structure**:

* Status mapping: `BATCH_STATE_PENDING`/`BATCH_STATE_RUNNING` → `in_progress`, `BATCH_STATE_SUCCEEDED` → `completed`, `BATCH_STATE_FAILED` → `failed`, `BATCH_STATE_CANCELLING` → `cancelling`, `BATCH_STATE_CANCELLED` → `cancelled`, `BATCH_STATE_EXPIRED` → `expired`
* Inline responses: Array in `dest.inlinedResponses`
* File-based responses: JSONL file in `dest.fileName`

**Note**: RFC3339 timestamps converted to Unix timestamps

***

## 7. Files API

<Note>
  Supports file upload for batch processing and multimodal requests.
</Note>

**Upload**: Multipart/form-data with `file` (binary) and `filename` (optional)

**Field mapping**:

* `name` → `id`
* `displayName` → `filename`
* `sizeBytes` → `size_bytes`
* `mimeType` → `content_type`
* `createTime` (RFC3339) → Converted to Unix timestamp

**Endpoints**:

* POST `/upload/storage/v1beta/files` - Upload
* GET `/v1beta/files?limit={limit}&pageToken={token}` (cursor pagination)
* GET `/v1beta/files/{file_id}` - Retrieve
* DELETE `/v1beta/files/{file_id}` - Delete
* GET `/v1beta/files/{file_id}/content` - Download

***

## 8. Image Generation

Gemini supports two image generation formats depending on the model:

1. **Standard Gemini Format**: Uses the `/v1beta/models/{model}:generateContent` endpoint
2. **Imagen Format**: Uses the `/v1beta/models/{model}:predict` endpoint for Imagen models (detected automatically)

## Parameter Mapping

| Parameter | Transformation |
| - | - |
| `prompt` | Text description of the image to generate |
| `n` | Number of images (mapped to `sampleCount` for Imagen, `candidateCount` for Gemini) |
| `size` | Image size in WxH format (e.g., `"1024x1024"`). Converted to Imagen's `imageSize` + `aspectRatio` format |
| `output_format` | Output format: `"png"`, `"jpeg"`, `"webp"`. Converted to MIME type for Imagen |
| `seed` | Seed for reproducible generation (passed directly) |
| `negative_prompt` | Negative prompt (passed directly) |
