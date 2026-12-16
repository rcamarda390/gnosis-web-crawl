---
title: "Containers"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#containers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Containers."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-containers-2.md
---

# Containers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#containers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Containers.

Container management operations

Operations: 9.

## GET /v1/containers

List containers

Lists containers for a provider.

Operation ID: listContainers. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /v1/containers: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | query | yes | ModelProvider | Provider to list containers for One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |
| limit | query | no | integer | Maximum number of containers to return (1-100, default 20) |
| after | query | no | string | Cursor for pagination |
| order | query | no | string | Sort order (asc/desc) One of: asc, desc |

## GET /v1/containers: responses

Response 200: Successful response

Content type: application/json. Schema: object

## GET /v1/containers: responses (cont. 1)

- object: string. The object type (always "list")
- data: array of object. List of container objects
  - id: string. The unique identifier for the container
  - object: string. The object type (always "container")
  - name: string. The name of the container
  - created_at: integer (int64). Unix timestamp of when the container was created
  - status: string. The status of a container. One of: running
  - expires_after: object. Expiration configuration for a container
    - anchor: string. The anchor point for expiration (e.g., "last_active_at")
    - minutes: integer. Number of minutes after anchor point
  - last_active_at: integer (int64). Unix timestamp of last activity
  - memory_limit: string. Memory limit for the container (e.g., "1g", "4g")
  - metadata: object, map of string to string. User-provided metadata
- first_id: string. ID of the first container in the list
- last_id: string. ID of the last container in the list
- has_more: boolean. Whether there are more containers to fetch
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - model: string. Model sent to that provider
