---
title: "Agent Gateway: GET /api/agents/history/histogram: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /api/agents/history/histogram: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-20.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-22.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /api/agents/history/histogram: responses.

## GET /api/agents/history/histogram: responses

Response 200: Success

Content type: application/json. Schema: AgentHistogramResult

- buckets: array of AgentHistogramBucket, required
  - timestamp: string (date-time), required
  - count: integer, required
  - success: integer, required
  - error: integer, required
- bucket_size_seconds: integer, required

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable.. Schema: BifrostError

## GET /api/agents/history/stats

Get agent history statistics

Returns counts, success rate as a percentage, and average latency in milliseconds.

Operation ID: agent_history_stats_get. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/agents/history/stats: parameters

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

## GET /api/agents/history/stats: responses

Response 200: Success

Content type: application/json. Schema: AgentLogStats

- total_entries: integer, required
- success_count: integer, required
- error_count: integer, required
- success_rate: number, required
- average_latency: number, required

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable.. Schema: BifrostError

## GET /api/agents/history/top-agents

Get top agents

Returns up to ten agents ranked by operation count.

Operation ID: agent_history_top_agents_get. Auth: ManagementBearerAuth or BasicAuth.
