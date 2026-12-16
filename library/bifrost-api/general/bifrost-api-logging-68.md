---
title: "Logging: GET /api/logs/sessions/{session_id}: responses (cont. 10)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/sessions/{session_id}: responses (cont. 10)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-67.md
  - by-subject/bifrost-api/general/bifrost-api-logging-69.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/sessions/{session_id}: responses (cont. 10).

## GET /api/logs/sessions/{session_id}: responses (cont. 10)

- pagination: object. Pagination metadata. Session logs are always sorted by timestamp; the sort_by field is not configurable.
  - limit: integer
  - offset: integer
  - order: string. One of: asc, desc
  - total_count: integer (int64). Total number of items matching the query
- count: integer (int64). Total log count for this session
- returned_count: integer. Number of logs returned in this response
- has_more: boolean

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/sessions/{session_id}/summary

Get aggregate totals for a session

Returns aggregate request count, token usage, cost, and duration for a single session.

Operation ID: getLogSessionSummaryById. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/logs/sessions/{session_id}/summary: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| session_id | path | yes | string | Parent request ID identifying the session |

### GET /api/logs/sessions/{session_id}/summary: responses

Response 200: Session summary retrieved successfully

Content type: application/json. Schema: object
Aggregate totals for a single parent-request session

- session_id: string
- count: integer (int64)
- total_cost: number
- total_tokens: integer (int64)
- started_at: string. Timestamp of the first log in the session (RFC3339 nanos)
- latest_at: string. Timestamp of the most recent log in the session (RFC3339 nanos)
- duration_ms: integer (int64)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/stats

Get log statistics

Returns statistics for logs matching the specified filters.

Operation ID: getLogsStats. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/logs/stats: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| providers | query | no | string | Comma-separated list of providers to filter by |
| models | query | no | string | Comma-separated list of models to filter by |
| status | query | no | string | Comma-separated list of statuses to filter by |
| objects | query | no | string | Comma-separated list of object types to filter by |
| selected_key_ids | query | no | string | Comma-separated list of selected key IDs to filter by |
| virtual_key_ids | query | no | string | Comma-separated list of virtual key IDs to filter by |
| project_ids | query | no | string | Comma-separated list of project IDs to filter by |
| topic_ids | query | no | string | Comma-separated list of Warp topic IDs to filter by: the requests Warp filed under any of them, as its list_topics tool reports them. A topic merged into one of these counts as it. Requests Warp has not indexed never match. |
| routing_rule_ids | query | no | string | Comma-separated list of routing rule IDs to filter by |
| routing_engine_used | query | no | string | Comma-separated list of routing engines to filter by (governance, routing-rule, loadbalancing, model-catalog, circuit-breaker, session-affinity, core) |
| tool_call_names | query | no | string | Comma-separated list of function names. Matches requests whose response called any of them, using the persisted tool_call_names metadata on the log row. Names are recorded even when content logging is disabled and stay on the row in hybrid storage mode; the call arguments are not. |
| complexity_tiers | query | no | string | Comma-separated list of routing complexity tiers to filter by (SIMPLE, MEDIUM, COMPLEX, or the legacy REASONING tier recorded on historical rows before it was merged into COMPLEX) |
| complexity_mechanisms | query | no | string | Comma-separated list of complexity decision mechanisms to filter by (semantic, decision, llm, session, or skipped) |
