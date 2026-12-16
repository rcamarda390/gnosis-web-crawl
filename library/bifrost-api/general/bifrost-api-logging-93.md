---
title: "Logging: GET /api/mcp-logs/{id}: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/mcp-logs/{id}: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-92.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/mcp-logs/{id}: responses (cont. 4).

## GET /api/mcp-logs/{id}: responses (cont. 4)

      - subject_token_missing: boolean. token_exchange only. True when there was nothing to exchange, including when the caller's Bifrost sign-in has expired; message says which
      - exchange_error: string. token_exchange only. The identity provider's error code and description when it refused the exchange
    - billed_usage: BifrostLLMUsage. Token usage information
      - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
      - prompt_tokens_details: ChatPromptTokensDetails
      - completion_tokens: integer. Number of output/completion tokens generated.
      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request
- latency: number. Execution time in milliseconds
- cost: number. Cost in dollars for this tool execution
- status: string. Execution status. One of: processing, success, error
- metadata: object. Custom metadata captured from request headers (configured via logging_headers or x-bf-lh-* prefix)
- plugin_logs: string. JSON-serialized plugin log entries grouped by plugin name
- redaction_mapping: object. Phase-scoped placeholder-to-original-value mappings for reversible MCP redactions. Present only on log detail responses when the caller has Logs:Reveal.
  - input: object, map of string to string
  - output: object, map of string to string
- created_at: string (date-time). When the log entry was created
- virtual_key: object. Full virtual key object (populated when virtual_key_id is set)

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
