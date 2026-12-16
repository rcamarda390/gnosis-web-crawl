---
title: "Providers: PUT /api/providers/{provider}: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: PUT /api/providers/{provider}: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-23.md
  - by-subject/bifrost-api/general/bifrost-api-providers-25.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: PUT /api/providers/{provider}: responses (cont. 3).

## PUT /api/providers/{provider}: responses (cont. 3)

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

## PUT /api/providers/{provider}: responses (cont. 4)

    - embedding: boolean
    - rerank: boolean
    - decisions: boolean. Decision requests via /v1/decisions. A typesafe or openai base serves them natively; other bases emulate them through the Responses API only when the compat plugin's convert_decision_to_responses is enabled, and otherwise return unsupported_operation
    - ocr: boolean
    - speech: boolean
    - speech_stream: boolean
    - transcription: boolean
    - transcription_stream: boolean
    - image_generation: boolean
    - image_generation_stream: boolean
    - image_edit: boolean
    - image_edit_stream: boolean
    - image_variation: boolean
    - video_generation: boolean
    - video_edit: boolean
    - video_retrieve: boolean
    - video_download: boolean
    - video_delete: boolean
    - video_list: boolean
    - video_remix: boolean
    - batch_create: boolean
    - batch_list: boolean
    - batch_retrieve: boolean
    - batch_cancel: boolean
    - batch_delete: boolean
    - batch_results: boolean
    - file_upload: boolean
    - file_list: boolean
    - file_retrieve: boolean
    - file_delete: boolean
    - file_content: boolean
    - container_create: boolean
    - container_list: boolean
    - container_retrieve: boolean
    - container_delete: boolean
    - container_file_create: boolean
    - container_file_list: boolean
    - container_file_retrieve: boolean
    - container_file_content: boolean
    - container_file_delete: boolean
    - passthrough: boolean
    - passthrough_stream: boolean
    - websocket_responses: boolean
    - realtime: boolean
    - live: boolean
    - cached_content_create: boolean
    - cached_content_list: boolean
    - cached_content_retrieve: boolean
    - cached_content_update: boolean
    - cached_content_delete: boolean
  - request_path_overrides: object, map of string to string
- openai_config: object. OpenAI-specific provider configuration
  - disable_store: boolean. When true, forces store=false on every outgoing OpenAI request. Default: false
