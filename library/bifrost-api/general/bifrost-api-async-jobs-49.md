---
title: "Async Jobs: GET /v1/async/images/variations/{job_id}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: GET /v1/async/images/variations/{job_id}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-48.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-50.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: GET /v1/async/images/variations/{job_id}: responses (cont. 5).

## GET /v1/async/images/variations/{job_id}: responses (cont. 5)

      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request

Response 202: Job is still pending or processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

- (fields of AsyncJobResponse listed above)

Response 404: Job not found or expired. Schema: BifrostError

## POST /v1/async/ocr

Create async OCR job

Submits an OCR request for asynchronous execution. Returns a job ID immediately
with HTTP 202. Poll the corresponding GET endpoint with the job ID to retrieve the result.

Operation ID: createAsyncOCR. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/async/ocr: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async-job-result-ttl | header | no | integer | Time-to-live in seconds for the job result after completion. Defaults to 3600 (1 hour). After expiry, the job result is automatically cleaned up. Default: 3600 |

## POST /v1/async/ocr: request body

Required: yes.

Content type: application/json. Schema: OCRRequest

- model: string, required. Model in provider/model format
- id: string. Optional unique identifier for the request
- document: OCRDocument, required
  - type: string. Type of document input: - document_url: A PDF URL or base64 data URL - image_url: An image URL. One of: document_url, image_url
  - document_url: string. URL or base64 data URL of the document (required when type is document_url)
  - image_url: string. URL of the image to process (required when type is image_url)
  - variant 1: object
    - type: string, required. One of: document_url
  - variant 2: object
    - type: string, required. One of: image_url
- fallbacks: array of string. Fallback models in provider/model format
- include_image_base64: boolean. Whether to include base64-encoded images in the response
- pages: array of integer. Specific page indices to process (0-based)
- image_limit: integer. Maximum number of images to extract per page
- image_min_size: integer. Minimum image size in pixels to extract
- table_format: string. Format for extracted tables (e.g., "markdown", "html")
- extract_header: boolean. Whether to extract page headers
- extract_footer: boolean. Whether to extract page footers
- confidence_scores_granularity: string. Granularity of confidence scores to include in the response. One of: page, block, word, document
- bbox_annotation_format: one of: object, object. Format for bounding box annotations. Supports text, json_object, and json_schema modes.
  - type: string, required. The format type. One of: text, json_object, json_schema
  - json_schema: object. JSON schema definition (required when type is json_schema)
    - schema: object. The JSON schema
    - name: string. Name of the schema
    - strict: boolean. Whether to enforce strict validation
  - variant 1: object
    - type: string. One of: text, json_object
  - variant 2: object
    - type: string, required. One of: json_schema

## POST /v1/async/ocr: request body (cont. 1)

- document_annotation_format: one of: object, object. Format for document-level annotations. Supports text, json_object, and json_schema modes.
  - type: string, required. The format type. One of: text, json_object, json_schema
  - json_schema: object. JSON schema definition (required when type is json_schema)
    - schema: object. The JSON schema
    - name: string. Name of the schema
    - strict: boolean. Whether to enforce strict validation
  - variant 1: object
    - type: string. One of: text, json_object
  - variant 2: object
    - type: string, required. One of: json_schema
- document_annotation_prompt: string. Custom prompt for document annotation

## POST /v1/async/ocr: responses

Response 202: Job accepted for processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job
