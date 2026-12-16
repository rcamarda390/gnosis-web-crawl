---
title: "Batch"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#batch
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Batch."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-batch-2.md
---

# Batch

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#batch · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Batch.

Batch processing operations

Operations: 5.

## GET /v1/batches

List batch jobs

Lists batch jobs for a provider.

Operation ID: listBatches. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /v1/batches: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | query | yes | ModelProvider | Provider to list batches for One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |
| limit | query | no | integer | Maximum number of batches to return |
| after | query | no | string | Cursor for pagination |
| before | query | no | string | Cursor for pagination |

## GET /v1/batches: responses

Response 200: Successful response

Content type: application/json. Schema: BatchListResponse

- object: string
- data: array of BatchRetrieveResponse
  - id: string
  - object: string
  - endpoint: string
  - input_file_id: string
  - completion_window: string
  - status: string. One of: validating, failed, in_progress, finalizing, completed, expired, cancelling, canceled, ended
  - request_counts: object
    - total: integer
    - completed: integer
    - failed: integer
    - succeeded: integer
    - expired: integer
    - canceled: integer
    - pending: integer
  - metadata: object, map of string to string
  - created_at: integer (int64)
  - expires_at: integer (int64)
  - in_progress_at: integer (int64)
  - finalizing_at: integer (int64)
  - completed_at: integer (int64)
  - failed_at: integer (int64)
  - expired_at: integer (int64)
  - cancelling_at: integer (int64)
  - cancelled_at: integer (int64)
  - output_file_id: string
  - error_file_id: string
  - errors: object
    - object: string
    - data: array of object
      - code: string
      - message: string
      - param: string
      - line: integer
  - processing_status: string
  - results_url: string
  - archived_at: integer (int64)
  - operation_name: string
  - done: boolean
  - progress: integer
  - extra_fields: BifrostResponseExtraFields. Additional fields included in responses
    - request_type: string. Type of request that was made
    - pricing_request_type: string. Request type used for pricing, when it differs from request_type
    - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
