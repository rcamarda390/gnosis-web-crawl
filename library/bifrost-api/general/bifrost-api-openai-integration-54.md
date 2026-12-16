---
title: "OpenAI Integration: GET /openai/v1/containers: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/containers: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-53.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-55.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/containers: responses (cont. 5).

## GET /openai/v1/containers: responses (cont. 5)

  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/containers

Create container (OpenAI format)

Creates a new container for storing files and data.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/containers).

Operation ID: openaiCreateContainer. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/containers: request body

Required: yes.

Content type: application/json. Schema: object

- provider: ModelProvider, required. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
- name: string, required. Name of the container
- expires_after: object. Expiration configuration for a container
  - anchor: string. The anchor point for expiration (e.g., "last_active_at")
  - minutes: integer. Number of minutes after anchor point
- file_ids: array of string. IDs of existing files to copy into this container
- memory_limit: string. Memory limit for the container (e.g., "1g", "4g")
- metadata: object, map of string to string. User-provided metadata

## POST /openai/v1/containers: responses

Response 200: Successful response

Content type: application/json. Schema: object

## POST /openai/v1/containers: responses (cont. 1)

- id: string. The unique identifier for the created container
- object: string. The object type (always "container")
- name: string. The name of the container
- created_at: integer (int64). Unix timestamp of when the container was created
- status: string. The status of a container. One of: running
- expires_after: object. Expiration configuration for a container
  - anchor: string. The anchor point for expiration (e.g., "last_active_at")
  - minutes: integer. Number of minutes after anchor point
- last_active_at: integer (int64). Unix timestamp of last activity
- memory_limit: string. Memory limit for the container
- metadata: object, map of string to string. User-provided metadata
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - model: string. Model sent to that provider
    - key: string. Name of the stored key used, never its ID or secret
    - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - model_id: string, required. Model ID sent to the provider
