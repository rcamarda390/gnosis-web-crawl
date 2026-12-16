---
title: "Logging: GET /api/logs/sessions/{session_id}: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/sessions/{session_id}: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-64.md
  - by-subject/bifrost-api/general/bifrost-api-logging-66.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/sessions/{session_id}: responses (cont. 4).

## GET /api/logs/sessions/{session_id}: responses (cont. 4)

      - action: string. What the guardrail did, or would have done when the rule only monitors. One of: detect, block, redact, transform
      - enforced: boolean. False when an output-monitor rule recorded the match without acting on it
  - plugin_logs: string. JSON object of plugin log entries grouped by plugin name. Output-monitor guardrail lines are prefixed [output-monitor]. Present only on log detail responses.
  - created_at: string (date-time)
  - token_usage: BifrostLLMUsage. Token usage information
    - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
    - prompt_tokens_details: ChatPromptTokensDetails
      - text_tokens: integer
      - audio_tokens: integer
      - image_tokens: integer
      - cached_read_tokens: integer. Tokens served from the prompt cache (cache hit). These tokens are already included in prompt_tokens and are billed at the reduced cache-read rate. Populated for all providers that support prompt caching (Anthropic, Bedrock, OpenAI, Gemini, xAI, etc.).
      - cached_write_tokens: integer. Tokens written to the prompt cache on this request (cache creation / write). These tokens are already included in prompt_tokens and are billed at the cache-creation rate. Populated for providers that separately report cache write tokens (Anthropic, Bedrock).
    - completion_tokens: integer. Number of output/completion tokens generated.
    - completion_tokens_details: ChatCompletionTokensDetails
      - text_tokens: integer
      - accepted_prediction_tokens: integer
      - audio_tokens: integer
      - citation_tokens: integer
      - num_search_queries: integer. Deprecated, use tool_usage.web_search.num_requests. Will be removed in 3.0.0.. Deprecated
      - reasoning_tokens: integer
      - image_tokens: integer
      - rejected_prediction_tokens: integer

## GET /api/logs/sessions/{session_id}: responses (cont. 5)

    - total_tokens: integer
    - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - web_search: object
    - cost: BifrostCost. Cost breakdown for the request
      - input_tokens_cost: number
      - output_tokens_cost: number
      - reasoning_tokens_cost: number. Cost for reasoning/thinking tokens (reasoning models)
      - citation_tokens_cost: number. Cost for citation tokens
      - search_queries_cost: number. Cost for web search queries
      - request_cost: number
      - total_cost: number
  - error_details: BifrostError. Error response from Bifrost
    - event_id: string
    - type: string
    - is_bifrost_error: boolean
    - status_code: integer
    - error: ErrorField
      - type: string
      - code: string
      - message: string
      - param: string
      - event_id: string
    - extra_fields: BifrostErrorExtraFields
      - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - original_model_requested: string. Deprecated: use routing_info.primary_model when routing_info.is_fallback is true, otherwise routing_info.model. For the model the caller asked for, read routing_info.requested_model.. Deprecated
      - resolved_model_used: string. Deprecated: use routing_info.resolved_key_alias.model_id when an alias matched, otherwise routing_info.model.. Deprecated
      - request_type: string
