---
title: "OpenAI Integration: GET /openai/v1/responses/{response_id}/input_items: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/responses/{response_id}/input_items: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-120.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-122.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/responses/{response_id}/input_items: responses (cont. 2).

## GET /openai/v1/responses/{response_id}/input_items: responses (cont. 2)

      - logprobs: array of object
      - refusal: string
      - cache_control: CacheControl. Cache control settings for content blocks
    - variant 3: object. Computer tool call output (computer_screenshot).
      - type: string. One of: computer_screenshot
      - file_id: string
      - image_url: string
  - async: boolean
  - action: object
  - error: one of: string, object
  - queries: array of string
  - results: array of object
  - summary: array of object
    - type: string, required. One of: summary_text
    - text: string, required
  - encrypted_content: string
- has_more: boolean
- first_id: string
- last_id: string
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

## GET /openai/v1/responses/{response_id}/input_items: responses (cont. 3)

    - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
    - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - primary_model: string. The primary attempt's model. Set only when a fallback ran.
    - requested_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - requested_model: string. Model the caller asked for, before anything changed it
    - server_side_fallback_model: string. Model that answered when Anthropic switched models inside one call
  - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - (fields of ModelProvider listed above)
