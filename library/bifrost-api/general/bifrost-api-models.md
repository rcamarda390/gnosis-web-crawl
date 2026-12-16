---
title: "Models"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#models
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Models."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-models-2.md
---

# Models

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#models · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Models.

Model listing and information

Operations: 1.

## GET /v1/models

List available models

Lists available models. If provider is not specified, lists all models from all configured providers.

If a virtual key is provided, Bifrost only lists (and only queries) providers allowed by that virtual key.

Operation ID: listModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /v1/models: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | query | no | ModelProvider | Filter by provider (e.g., openai, anthropic, bedrock) One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |
| page_size | query | no | integer | Maximum number of models to return |
| page_token | query | no | string | Token for pagination |

## GET /v1/models: responses

Response 200: Successful response

Content type: application/json. Schema: ListModelsResponse

## GET /v1/models: responses (cont. 1)

- data: array of Model
  - id: string. Model ID in provider/model format
  - canonical_slug: string
  - name: string
  - normalized_name: string. Human-readable name derived from the Bifrost datasheet base model (e.g. "Claude Sonnet 4.5"). Only present when the model has a matching entry in the Bifrost pricing catalog.
  - deployment: string
  - created: integer (int64)
  - context_length: integer
  - max_input_tokens: integer
  - max_output_tokens: integer
  - architecture: object
    - modality: string
    - tokenizer: string
    - instruct_type: string
    - input_modalities: array of string
    - output_modalities: array of string
  - pricing: object
    - prompt: string
    - completion: string
    - request: string
    - image: string
    - web_search: string
    - internal_reasoning: string
    - input_cache_read: string
    - input_cache_write: string
  - top_provider: object
    - is_moderated: boolean
    - context_length: integer
    - max_completion_tokens: integer
  - per_request_limits: object
    - prompt_tokens: integer
    - completion_tokens: integer
  - supported_parameters: array of string
  - default_parameters: object
    - temperature: number
    - top_p: number
    - frequency_penalty: number
  - reasoning: object. Reasoning capabilities advertised by the provider's list-models API (e.g. OpenRouter's per-model reasoning object). Fields are omitted when the provider does not report them; supported_efforts and default_effort are absent for models whose reasoning has no selectable effort level.
    - mandatory: boolean
    - default_enabled: boolean
    - supported_efforts: array of string
    - default_effort: string
  - hugging_face_id: string
  - description: string
  - owned_by: string
  - supported_methods: array of string
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
