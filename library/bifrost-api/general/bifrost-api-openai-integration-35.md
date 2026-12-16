---
title: "OpenAI Integration: POST /openai/v1/batches: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/batches: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-34.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-36.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/batches: request body.

## POST /openai/v1/batches: request body

Required: yes.

Content type: application/json. Schema: BatchCreateRequest

- model: string, required. Model in provider/model format
- input_file_id: string. OpenAI-style file ID
- requests: array of object. Anthropic-style inline requests
  - custom_id: string, required
  - method: string
  - url: string
  - body: object
  - params: object
- endpoint: string. One of: /v1/chat/completions, /v1/embeddings, /v1/completions, /v1/responses, /v1/messages
- completion_window: string. e.g., "24h"
- metadata: object, map of string to string

## POST /openai/v1/batches: responses

Response 200: Successful response

Content type: application/json. Schema: BatchCreateResponse

## POST /openai/v1/batches: responses (cont. 1)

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
- output_file_id: string
- error_file_id: string
- processing_status: string
- results_url: string
- operation_name: string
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
