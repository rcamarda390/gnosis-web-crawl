---
title: "Warp: POST /api/warp/chat: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: POST /api/warp/chat: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-3.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: POST /api/warp/chat: responses (cont. 1).

## POST /api/warp/chat: responses (cont. 1)

- answer: string, required
- tool_calls: array of object, required. What Warp queried, in order. The result payloads are deliberately absent: the model consumed them, and echoing them would multiply the response size for no reader benefit.
  - name: string, required
  - arguments: string
  - duration_ms: integer, required
  - failed: boolean
- iterations: integer, required. How many model round trips the answer took.
- conversation_id: string. The thread this turn was filed under. Absent when Warp history is unavailable.
- finish_reason: string
- usage: BifrostLLMUsage. Token usage summed across every model round trip in the request. Warp runs on its own Bifrost instance with no logging plugin - deliberately, so its calls do not pollute the log table it reads - which means this is the only place its spend is reported.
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

## POST /api/warp/chat: responses (cont. 2)

    - audio_tokens: integer
    - citation_tokens: integer
    - num_search_queries: integer. Deprecated, use tool_usage.web_search.num_requests. Will be removed in 3.0.0.. Deprecated
    - reasoning_tokens: integer
    - image_tokens: integer
    - rejected_prediction_tokens: integer
  - total_tokens: integer
  - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
    - web_search: object
      - num_requests: integer. Number of billable web search calls.
  - cost: BifrostCost. Cost breakdown for the request
    - input_tokens_cost: number
    - output_tokens_cost: number
    - reasoning_tokens_cost: number. Cost for reasoning/thinking tokens (reasoning models)
    - citation_tokens_cost: number. Cost for citation tokens
    - search_queries_cost: number. Cost for web search queries
    - request_cost: number
    - total_cost: number
- error: object. Present when the request failed. The codes are the closed set the agent emits; both fields are always populated when the object is present.
  - code: string, required. One of: upstream_error, access_denied, budget_exceeded, rate_limited, model_blocked, max_iterations, timeout, cancelled
  - message: string, required

Response 400: Bad request. Schema: BifrostError

Response 403: Caller lacks WarpSession View (enterprise)

Response 409: Warp's settings name a virtual key (virtual_key_id) that no longer exists, and the caller has no identity of their own to use instead. An administrator chooses another key in Warp's settings.. Schema: BifrostError

Response 413: Conversation exceeds the server's history limit. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Warp cannot answer yet. reason says why: no_log_store when the deployment persists no logs, not_configured when it has no usable settings or no model client. The dashboard treats them differently - the first hides the launcher, the second links to settings.. Schema: WarpUnavailable
