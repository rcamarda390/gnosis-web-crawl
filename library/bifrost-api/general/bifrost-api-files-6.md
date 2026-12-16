---
title: "Files: GET /v1/files/{file_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#files
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Files: GET /v1/files/{file_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-files.md
  - by-subject/bifrost-api/general/bifrost-api-files-5.md
  - by-subject/bifrost-api/general/bifrost-api-files-7.md
---

# Files

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#files · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Files: GET /v1/files/{file_id}.

## GET /v1/files/{file_id}

Retrieve file metadata

Retrieves metadata for a specific file.

Operation ID: retrieveFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /v1/files/{file_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| file_id | path | yes | string | The ID of the file |
| provider | query | yes | ModelProvider | The provider of the file One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |

## GET /v1/files/{file_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

- id: string
- object: string
- bytes: integer (int64)
- created_at: integer (int64)
- filename: string
- purpose: string. One of: batch, assistants, fine-tune, vision, batch_output, user_data, responses, evals
- status: string. One of: uploaded, processed, processing, error, deleted
- status_details: string
- expires_at: integer (int64)
- storage_backend: string
- storage_uri: string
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
