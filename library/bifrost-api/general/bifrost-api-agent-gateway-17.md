---
title: "Agent Gateway: POST /api/agents: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /api/agents: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-16.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-18.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /api/agents: responses (cont. 2).

## POST /api/agents: responses (cont. 2)

- created_at: string (date-time), required
- updated_at: string (date-time), required

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/agents/history

List agent history

Search Agent Gateway operations and events. hydrate=true returns request operations with child events and payloads; otherwise returns compact metadata. Payload credentials are redacted.

Operation ID: agent_history_get. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/agents/history: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| agent_name | query | no | string | Accepts repeated parameters or comma-separated values. |
| operation | query | no | string | Accepts repeated parameters or comma-separated values. |
| user_id | query | no | string | Accepts repeated parameters or comma-separated values. |
| virtual_key_id | query | no | string | Accepts repeated parameters or comma-separated values. |
| team_id | query | no | string | Accepts repeated parameters or comma-separated values. |
| customer_id | query | no | string | Accepts repeated parameters or comma-separated values. |
| business_unit_id | query | no | string | Accepts repeated parameters or comma-separated values. |
| project_id | query | no | string | Accepts repeated parameters or comma-separated values. |
| event_type | query | no | string | Accepts repeated parameters or comma-separated values. |
| task_state | query | no | string | Accepts repeated parameters or comma-separated values. |
| status | query | no | string | Accepts repeated parameters or comma-separated values. |
| record_kind | query | no | string | Accepts repeated parameters or comma-separated values. |
| request_id | query | no | string |  |
| trace_id | query | no | string |  |
| task_id | query | no | string |  |
| context_id | query | no | string |  |
| push_config_id | query | no | string |  |
| caller_correlation_id | query | no | string | Operations whose caller sent this x-bf-agent-correlation-id (an agent's A2A task ID when it follows the integration guide). |
| delivery_id | query | no | string |  |
| attempt_id | query | no | string |  |
| search | query | no | string |  |
| start_time | query | no | string (date-time) | RFC3339 timestamp. |
| end_time | query | no | string (date-time) | RFC3339 timestamp. |
| group_sessions | query | no | boolean | Group sessions unless an explicit request, trace, task, context, push configuration, delivery, or attempt ID is supplied. |

## GET /api/agents/history: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Default: 50 |
| offset | query | no | integer | Default: 0 |
| sort_by | query | no | string | One of: timestamp, latency Default: "timestamp" |
| order | query | no | string | One of: asc, desc Default: "desc" |
| selected_id | query | no | string |  |
| hydrate | query | no | boolean | Default: false |

## GET /api/agents/history: responses

Response 200: Success

Content type: application/json. Schema: one of: AgentLogHistoryResult, AgentLogOperationResult
