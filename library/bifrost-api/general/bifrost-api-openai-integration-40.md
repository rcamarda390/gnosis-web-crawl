---
title: "OpenAI Integration: GET /openai/v1/batches/{batch_id}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/batches/{batch_id}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-39.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-41.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/batches/{batch_id}: responses (cont. 5).

## GET /openai/v1/batches/{batch_id}: responses (cont. 5)

  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/batches/{batch_id}/cancel

Cancel batch job (OpenAI format)

Cancels a batch processing job.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/batches/{batch_id}/cancel).

Operation ID: openaiCancelBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/batches/{batch_id}/cancel: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string | Batch job ID to cancel |
| provider | query | no | string | Provider for the batch |

## POST /openai/v1/batches/{batch_id}/cancel: responses

Response 200: Successful response

Content type: application/json. Schema: object

- id: string
- object: string
- status: string. One of: validating, failed, in_progress, finalizing, completed, expired, cancelling, canceled, ended
- request_counts: object
  - total: integer
  - completed: integer
  - failed: integer
  - succeeded: integer
  - expired: integer
  - canceled: integer
  - pending: integer
- cancelling_at: integer (int64)
- cancelled_at: integer (int64)
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - model: string. Model sent to that provider
    - key: string. Name of the stored key used, never its ID or secret
    - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - model_id: string, required. Model ID sent to the provider
      - model_name: string. Canonical model name, used for pricing and logs
      - model_family: string. Resolved model family
    - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
