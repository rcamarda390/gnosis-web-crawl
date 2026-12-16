---
title: "Agent Gateway: GET /api/agents/history: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /api/agents/history: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-17.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-19.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /api/agents/history: responses (cont. 1).

## GET /api/agents/history: responses (cont. 1)

- variant 1: AgentLogHistoryResult
  - logs: array of AgentLogSummary, required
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
  - pagination: AgentPaginationOptions, required
    - limit: integer, required
    - offset: integer, required
    - sort_by: string, required

## GET /api/agents/history: responses (cont. 2)

    - order: string, required
    - total_count: integer, required
    - selected_offset: integer
- variant 2: AgentLogOperationResult
  - logs: array of AgentLogOperation, required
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
