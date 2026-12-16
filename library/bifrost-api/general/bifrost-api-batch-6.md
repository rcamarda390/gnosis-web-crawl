---
title: "Batch: GET /v1/batches/{batch_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#batch
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Batch: GET /v1/batches/{batch_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-batch.md
  - by-subject/bifrost-api/general/bifrost-api-batch-5.md
  - by-subject/bifrost-api/general/bifrost-api-batch-7.md
---

# Batch

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#batch · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Batch: GET /v1/batches/{batch_id}.

## GET /v1/batches/{batch_id}

Retrieve a batch job

Retrieves a specific batch job by ID.

Operation ID: retrieveBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /v1/batches/{batch_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string | The ID of the batch to retrieve |
| provider | query | yes | ModelProvider | The provider of the batch One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |

## GET /v1/batches/{batch_id}: responses

Response 200: Successful response

Content type: application/json. Schema: BatchRetrieveResponse

## GET /v1/batches/{batch_id}: responses (cont. 1)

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
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - model: string. Model sent to that provider
