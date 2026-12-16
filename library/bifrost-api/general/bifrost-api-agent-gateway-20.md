---
title: "Agent Gateway: GET /api/agents/history/filterdata"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /api/agents/history/filterdata."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-19.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-21.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /api/agents/history/filterdata.

## GET /api/agents/history/filterdata

Get agent history filter values

Return up to 100 matching values per requested dimension.

Operation ID: agent_history_filterdata_get. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/agents/history/filterdata: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| dimensions | query | no | string | Comma-separated users, virtual_keys, teams, customers, business_units, or projects. Omit to return all dimensions. |
| q | query | no | string | Search text for dimension values. |

### GET /api/agents/history/filterdata: responses

Response 200: Success

Content type: application/json. Schema: AgentFilterData

- users: array of AgentFilterKeyPair
  - id: string, required
  - name: string, required
- virtual_keys: array of AgentFilterKeyPair
  - (fields of AgentFilterKeyPair listed above)
- teams: array of AgentFilterKeyPair
  - (fields of AgentFilterKeyPair listed above)
- customers: array of AgentFilterKeyPair
  - (fields of AgentFilterKeyPair listed above)
- business_units: array of AgentFilterKeyPair
  - (fields of AgentFilterKeyPair listed above)
- projects: array of AgentFilterKeyPair
  - (fields of AgentFilterKeyPair listed above)

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable.. Schema: BifrostError

## GET /api/agents/history/histogram

Get agent history histogram

Returns operation counts in time buckets selected from the requested time range.

Operation ID: agent_history_histogram_get. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/agents/history/histogram: parameters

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
