---
title: "Relays: GET /api/relay-logs: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relay-logs: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-2.md
  - by-subject/bifrost-api/general/bifrost-api-relays-4.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relay-logs: responses (cont. 3).

## GET /api/relay-logs: responses (cont. 3)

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
      - mcp_request_type: string
      - a2a_request_type: string. Agent Gateway operation, for A2A errors
      - a2a_agent_name: string
      - error_type: string. Normalized, low-cardinality classification of why the request failed, declared by whichever component refused it. Prefixed by fault domain (caller_, policy_, provider_, bifrost_). Absent on failures that were not classified at source.

## GET /api/relay-logs: responses (cont. 4)

      - retry_after_ms: integer (int64). The provider's hint for how long to wait before retrying, in milliseconds, read from its retry-after-ms or Retry-After header or its google.rpc.RetryInfo error detail, and clamped to between 1000 and 300000. Absent when the provider gave no explicit hint.
      - raw_request: any. Raw provider request, when raw request capture is enabled
      - raw_response: any. Raw provider response, when raw response capture is enabled
      - converted_request_type: string
      - dropped_compat_plugin_params: array of string
      - latency: integer (int64). Latency in milliseconds
      - key_statuses: array of object. Per-key results, for requests that ran on every key such as listing models
      - fallback_attempts: array of object. Set when the primary and every fallback failed and the primary's error was returned: what became of each fallback, in chain order. A fallback refused before reaching its provider (for example by a virtual key that does not allow it) is only visible here.
      - mcp_auth_required: object. Set when a per-user MCP tool needs the caller to complete an inline auth flow
      - billed_usage: BifrostLLMUsage. Token usage information
- pagination: object, required. Pagination metadata of a Relay Logs page. Relay logs sort by timestamp, latency or cost only.
  - limit: integer, required
  - offset: integer, required
  - sort_by: string, required. One of: timestamp, latency, cost
  - order: string, required. One of: asc, desc
  - total_count: integer (int64), required
- has_logs: boolean, required. Whether any relay log exists at all, so an empty page can be told from an empty store.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/relay-logs: responses (cont. 5)

Response 503: Logs store is unavailable. Schema: BifrostError
