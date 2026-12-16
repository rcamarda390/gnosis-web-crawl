---
title: "Providers: POST /api/providers: request body (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers: request body (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-10.md
  - by-subject/bifrost-api/general/bifrost-api-providers-12.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers: request body (cont. 4).

## POST /api/providers: request body (cont. 4)

      - type: string. Source type of the value. One of: plain_text, env, vault
  - password: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - ca_cert_pem: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
- send_back_raw_request: boolean
- send_back_raw_response: boolean
- store_raw_request_response: boolean
- ignore_provider_cost: boolean. Ignore the provider-reported usage cost and price requests from Bifrost's model catalog instead. Default: false

## POST /api/providers: request body (cont. 5)

- raw_request_response_mode: string. Which requests the raw request/response toggles apply to. errors_only limits them to requests that reached the provider and failed; a request that asks for raw data through a per-request override still receives it on success. One of: all, errors_only. Default: "all"
- custom_provider_config: object. Custom provider configuration
  - is_key_less: boolean
  - does_not_send_done_marker: boolean. Provider ends streams on finish_reason without sending a data: [DONE] marker. Without this, a provider that also keeps the connection open leaves the stream waiting for a marker it never sends.
  - wait_for_usage: boolean. With does_not_send_done_marker, keep reading past finish_reason so the trailing usage-only chunk is not dropped. A silent upstream then ends the stream on network_config.stream_idle_timeout_in_seconds.
  - base_provider_type: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - (fields of ModelProvider listed above)
  - allowed_requests: object. Allowed request types for custom providers. When set, only operations whose flag is true are allowed; omit allowed_requests entirely to allow every operation.
    - list_models: boolean
    - model_retrieve: boolean
    - text_completion: boolean
    - text_completion_stream: boolean
    - chat_completion: boolean
    - chat_completion_stream: boolean
    - responses: boolean
    - responses_stream: boolean
    - responses_retrieve: boolean
    - responses_delete: boolean
    - responses_cancel: boolean
    - responses_input_items: boolean
    - count_tokens: boolean
    - compaction: boolean
