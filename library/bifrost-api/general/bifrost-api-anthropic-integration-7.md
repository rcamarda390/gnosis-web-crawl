---
title: "Anthropic Integration: POST /anthropic/v1/messages/batches/{batch_id}/cancel"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: POST /anthropic/v1/messages/batches/{batch_id}/cancel."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-6.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-8.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: POST /anthropic/v1/messages/batches/{batch_id}/cancel.

## POST /anthropic/v1/messages/batches/{batch_id}/cancel

Cancel batch job (Anthropic format)

Cancels a batch processing job.

Operation ID: anthropicCancelBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /anthropic/v1/messages/batches/{batch_id}/cancel: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string | Batch job ID to cancel |
| x-model-provider | header | no | string | Provider for the batch |

### POST /anthropic/v1/messages/batches/{batch_id}/cancel: responses

Response 200: Successful response

Content type: application/json. Schema: object

- id: string
- type: string. Default: "message_batch"
- processing_status: string. One of: in_progress, ended, canceling
- request_counts: object
  - processing: integer
  - succeeded: integer
  - errored: integer
  - canceled: integer
  - expired: integer
- ended_at: string (date-time), nullable
- created_at: string (date-time)
- expires_at: string (date-time)
- archived_at: string (date-time), nullable
- cancel_initiated_at: string (date-time), nullable
- results_url: string, nullable

Response 400: Bad request

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message

Response 500: Internal server error

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message

## GET /anthropic/v1/messages/batches/{batch_id}/results

Get batch results (Anthropic format)

Retrieves results of a completed batch job.

Operation ID: anthropicGetBatchResults. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /anthropic/v1/messages/batches/{batch_id}/results: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string | Batch job ID |
| x-model-provider | header | no | string | Provider for the batch |

### GET /anthropic/v1/messages/batches/{batch_id}/results: responses

Response 200: Successful response (JSONL stream)

Content type: application/x-ndjson. Schema: string

Response 400: Bad request

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message

Response 500: Internal server error

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message

## POST /anthropic/v1/messages/count_tokens

Count tokens (Anthropic format)

Counts the number of tokens in a message request.

Operation ID: anthropicCountTokens. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /anthropic/v1/messages/count_tokens: request body

Required: yes.

Content type: application/json. Schema: AnthropicMessageRequest
