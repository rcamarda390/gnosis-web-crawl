---
title: "Agent Gateway: GET /api/agents/history/{id}: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /api/agents/history/{id}: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-23.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-25.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /api/agents/history/{id}: responses (cont. 3).

## GET /api/agents/history/{id}: responses (cont. 3)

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
- variant 2: AgentLogOperation
  - raw_request: string. Base64-encoded upstream body bytes, when raw capture is available.
  - raw_response: string. Base64-encoded upstream body bytes, when raw capture is available.
  - session_child_count: integer
  - id: string, required
  - timestamp: string (date-time), required
  - record_kind: string, required
  - operation: string, required
  - status: string, required
  - agent_name: string, required
  - user_id: string
  - user_name: string
  - virtual_key_id: string
  - virtual_key_name: string
  - team_id: string
  - team_name: string
  - team_ids: array of string
  - team_names: array of string
  - customer_id: string
  - customer_name: string
  - customer_ids: array of string
  - customer_names: array of string

## GET /api/agents/history/{id}: responses (cont. 4)

  - business_unit_id: string
  - business_unit_name: string
  - business_unit_ids: array of string
  - business_unit_names: array of string
  - project_id: string
  - project_name: string
  - budget_ids: array of string
  - rate_limit_ids: array of string
  - request_id: string, required
  - trace_id: string
  - task_id: string
  - context_id: string
  - message_id: string
  - request_message_id: string
  - response_message_id: string
  - artifact_id: string
  - push_config_id: string
  - caller_correlation_id: string. The caller's x-bf-agent-correlation-id, stored as sent. Agents that follow the integration guide send their A2A task ID, which links a subagent operation to its caller.
  - delivery_id: string
  - attempt_id: string
  - event_sequence: integer
  - event_type: string
  - task_state: string
  - downstream_transport: string
  - upstream_transport: string
  - latency: number
  - upstream_latency: number
  - overhead_latency: number
  - overhead_breakdown: array of AgentOverheadBucket
    - (fields of AgentOverheadBucket listed above)
  - content_type: string
  - input: string
  - request_body: string
  - response_body: string
  - event_body: string
  - plugin_logs: string
  - error_details: BifrostError. Error response from Bifrost
    - (fields of BifrostError listed above)
  - events: array of AgentLogDetail, required
    - (fields of AgentLogDetail listed above)

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable.. Schema: BifrostError
