---
title: "Logging: GET /api/mcp-logs: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/mcp-logs: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-81.md
  - by-subject/bifrost-api/general/bifrost-api-logging-83.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/mcp-logs: responses.

## GET /api/mcp-logs: responses

Response 200: Successful response

Content type: application/json. Schema: object
Search MCP logs response

- logs: array of object
  - id: string. Unique identifier for the log entry
  - llm_request_id: string. Links to the LLM request that triggered this tool call
  - project_id: string, nullable. The governance project the tool call was scoped to, or null when it named none. Recorded on the row, but the MCP log queries cannot filter on it.
  - project_name: string, nullable. The project's name as it stood when the tool call was served.
  - timestamp: string (date-time). When the tool execution started
  - tool_name: string. Name of the MCP tool that was executed
  - server_label: string. Label of the MCP server that provided the tool
  - virtual_key_id: string. ID of the virtual key used for this tool execution
  - virtual_key_name: string. Name of the virtual key used for this tool execution
  - user_email: string, nullable. Email of the user the request was attributed to, recorded at request time. Set by enterprise governance for user sessions and for virtual keys assigned to a user.
  - client_ip: string, nullable. The caller's IP, taken from the leftmost X-Forwarded-For entry, else X-Real-IP, else the TCP peer address. The headers are sent by the caller and not verified. Recorded only when logs_store.capture_client_ip is true.
  - arguments: object. Tool execution arguments
  - result: object. Tool execution result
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

## GET /api/mcp-logs: responses (cont. 1)

      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - original_model_requested: string. Deprecated: use routing_info.primary_model when routing_info.is_fallback is true, otherwise routing_info.model. For the model the caller asked for, read routing_info.requested_model.. Deprecated
      - resolved_model_used: string. Deprecated: use routing_info.resolved_key_alias.model_id when an alias matched, otherwise routing_info.model.. Deprecated
      - request_type: string
      - mcp_request_type: string
      - a2a_request_type: string. Agent Gateway operation, for A2A errors
      - a2a_agent_name: string
      - error_type: string. Normalized, low-cardinality classification of why the request failed, declared by whichever component refused it. Prefixed by fault domain (caller_, policy_, provider_, bifrost_). Absent on failures that were not classified at source.
      - retry_after_ms: integer (int64). The provider's hint for how long to wait before retrying, in milliseconds, read from its retry-after-ms or Retry-After header or its google.rpc.RetryInfo error detail, and clamped to between 1000 and 300000. Absent when the provider gave no explicit hint.
      - raw_request: any. Raw provider request, when raw request capture is enabled
      - raw_response: any. Raw provider response, when raw response capture is enabled
      - converted_request_type: string
      - dropped_compat_plugin_params: array of string
      - latency: integer (int64). Latency in milliseconds
