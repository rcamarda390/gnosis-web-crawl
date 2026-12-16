---
title: "Agent Gateway: GET /api/agents/history/{id}: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /api/agents/history/{id}: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-22.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-24.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /api/agents/history/{id}: responses (cont. 1).

## GET /api/agents/history/{id}: responses (cont. 1)

- variant 1: AgentLogDetail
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
    - name: string, required
    - duration_us: number, required
  - content_type: string
  - input: string
  - request_body: string
  - response_body: string
  - event_body: string
  - plugin_logs: string

## GET /api/agents/history/{id}: responses (cont. 2)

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
      - mcp_request_type: string
      - a2a_request_type: string. Agent Gateway operation, for A2A errors
      - a2a_agent_name: string
      - error_type: string. Normalized, low-cardinality classification of why the request failed, declared by whichever component refused it. Prefixed by fault domain (caller_, policy_, provider_, bifrost_). Absent on failures that were not classified at source.
