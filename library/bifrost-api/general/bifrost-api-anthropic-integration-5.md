---
title: "Anthropic Integration: POST /anthropic/v1/messages/batches"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: POST /anthropic/v1/messages/batches."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-4.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-6.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: POST /anthropic/v1/messages/batches.

## POST /anthropic/v1/messages/batches

Create batch job (Anthropic format)

Creates a batch processing job using Anthropic format.
Use x-model-provider header to specify the provider.

Operation ID: anthropicCreateBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /anthropic/v1/messages/batches: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-model-provider | header | no | string | Provider to use (defaults to anthropic) |

### POST /anthropic/v1/messages/batches: request body

Required: yes.

Content type: application/json. Schema: object

- requests: array of object, required. Array of batch request items
  - custom_id: string, required. Unique identifier for this request
  - params: object, required. Request parameters (same as AnthropicMessageRequest)

### POST /anthropic/v1/messages/batches: responses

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

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object

## GET /anthropic/v1/messages/batches/{batch_id}

Retrieve batch job (Anthropic format)

Retrieves details of a batch processing job.

Operation ID: anthropicRetrieveBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /anthropic/v1/messages/batches/{batch_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string | Batch job ID |
| x-model-provider | header | no | string | Provider for the batch |

### GET /anthropic/v1/messages/batches/{batch_id}: responses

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

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object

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

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object
