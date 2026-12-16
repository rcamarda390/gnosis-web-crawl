---
title: "OpenAI Integration: GET /openai/v1/containers/{container_id}/files/{file_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/containers/{container_id}/files/{file_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-65.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-67.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/containers/{container_id}/files/{file_id}.

## GET /openai/v1/containers/{container_id}/files/{file_id}

Retrieve file from container (OpenAI format)

Retrieves metadata for a specific file in a container.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/containers/{container_id}/files/{file_id}).

Operation ID: openaiRetrieveContainerFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /openai/v1/containers/{container_id}/files/{file_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| container_id | path | yes | string | Container ID |
| file_id | path | yes | string | File ID |
| provider | query | no | string | Provider for the container (defaults to openai) |

## GET /openai/v1/containers/{container_id}/files/{file_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object
Response from retrieving a file from a container

- id: string. The unique identifier for the file
- object: string. The object type (always "container.file")
- container_id: string. The ID of the container this file belongs to
- path: string. The path of the file within the container
- bytes: integer (int64). The size of the file in bytes
- created_at: integer (int64). Unix timestamp of when the file was created
- source: string. The source of the file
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
