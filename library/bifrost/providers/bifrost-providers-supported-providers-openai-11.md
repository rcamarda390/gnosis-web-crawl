---
title: "OpenAI: List Batches"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAI: List Batches."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-10.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-12.md
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAI: List Batches.

## List Batches

Query Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| limit | int | ❌ | Results per page |
| after | string | ❌ | Pagination cursor |

## Retrieve / Cancel Batch

Operations:

* GET /v1/batches/{batch_id} - Get batch [BifrostBatchRetrieveResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/batch.go#L167) ([docs](https://platform.openai.com/docs/api-reference/batch/retrieve))
* POST /v1/batches/{batch_id}/cancel - Cancel batch ([docs](https://platform.openai.com/docs/api-reference/batch/cancel))

## Get Results

1. Batch must be completed (has output_file_id)
2. Download output file via Files API
3. Parse JSONL - each [BatchResultItem](https://github.com/maximhq/bifrost/blob/main/core/schemas/batch.go#L254): {id, custom_id, response: {status_code, body}}

## 12. List Models

GET /v1/models - Lists available models with metadata. Model IDs in Bifrost responses are prefixed with openai/ (e.g., openai/gpt-4o). Results are aggregated from all configured API keys. No request body or parameters required.

## 13. Video Generation

## Generate (POST /v1/videos)

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | e.g., sora-2 |
| prompt | string | ✅ | Text description of the video |
| input_reference | string | ❌ | Input image for image-to-video. Must be a base64 data URL (e.g., data:image/png;base64,...). Plain URLs are not accepted. |
| seconds | string | ❌ | Duration in seconds |
| size | string | ❌ | Resolution: 720x1280 (default), 1280x720, 1024x1792, 1792x1024 |

Response: [BifrostVideoGenerationResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/videos.go) - id, status, model, prompt, created_at

Job Statuses: queued → in_progress → completed / failed

## Retrieve / Download / Delete / List / Remix

| Operation | Endpoint | Notes |
| - | - | - |
| Get status | GET /v1/videos/{id} | Poll until status: completed |
| Download | GET /v1/videos/{id}/content | Returns raw video bytes |
| Delete | DELETE /v1/videos/{id} | Removes video job |
| List jobs | GET /v1/videos | Query params: after, limit, order |
| Remix | POST /v1/videos/{id}/remix | Body: {"prompt": "..."} |

## 14. Context Compaction

Compresses a conversation into an opaque encrypted item that can be reused in future Responses API calls, reducing token costs for long-running conversations.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier |
| input | string/array | ✅\* | Conversation to compact. Required unless previous_response_id is set. Accepts the same format as the Responses API input field, including prior compaction items (type: "response.compaction"). |
| previous_response_id | string | ✅\* | ID of a previously stored response to compact instead of sending full input. |
| instructions | string | ❌ | System instructions preserved across the compacted context. |
| prompt_cache_key | string | ❌ | Prompt caching key. |
| prompt_cache_retention | string | ❌ | Cache retention duration. |
| service_tier | string | ❌ | Service tier preference. |
| fallbacks | array | ❌ | Bifrost fallback model list. |

Endpoint: POST /v1/responses/compact
