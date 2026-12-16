---
title: "Logging: GET /api/logs/sessions/{session_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/sessions/{session_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-62.md
  - by-subject/bifrost-api/general/bifrost-api-logging-64.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/sessions/{session_id}.

## GET /api/logs/sessions/{session_id}

Get logs for a session

Returns the paginated logs belonging to a single parent-request session
(grouped by parent_request_id). Sorted ascending by timestamp by default.

Operation ID: getLogSessionById. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/logs/sessions/{session_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| session_id | path | yes | string | Parent request ID identifying the session |
| limit | query | no | integer | Number of logs to return (default 500, max 500) Default: 500 |
| offset | query | no | integer | Number of logs to skip Default: 0 |
| order | query | no | string | Sort order (default asc) One of: asc, desc Default: "asc" |

## GET /api/logs/sessions/{session_id}: responses

Response 200: Session logs retrieved successfully

Content type: application/json. Schema: object
Paginated logs for a single parent-request session

## GET /api/logs/sessions/{session_id}: responses (cont. 1)

- session_id: string
- logs: array of LogEntry
  - id: string
  - project_id: string, nullable. The governance project the request was scoped to, or null when it named none. This is the resolved project, not the header the caller sent.
  - project_name: string, nullable. The project's name as it stood when the request was served, kept on the row so it still reads correctly after a rename or a delete.
  - parent_request_id: string
  - provider: string
  - model: string
  - status: string. One of: processing, success, error
  - object: string
  - timestamp: string (date-time)
  - number_of_retries: integer
  - fallback_index: integer
  - latency: number
  - cost: number
  - selected_key_id: string
  - selected_key_name: string
  - virtual_key_id: string
  - virtual_key_name: string, nullable
  - routing_engines_used: array of string. Routing engines that acted on this request (governance, routing-rule, loadbalancing, model-catalog, circuit-breaker, session-affinity, core). core records fallback transitions; loadbalancing and circuit-breaker appear only in Bifrost Enterprise.
  - tool_call_names: array of string, nullable. Distinct function names the response called. Always recorded, even when content logging is disabled, and kept on the log row in hybrid storage mode. Use the tool_call_names query filter to search on it. Full tool calls with arguments are in tool_calls and are available only when content is retained.
  - routing_rule_id: string, nullable
  - routing_rule_name: string, nullable
  - model_router_id: string, nullable. The model router that took the request; omitted when none did.
  - model_router_name: string, nullable
  - complexity_tier: string, nullable. Complexity tier used for routing; null when no routing rule referenced complexity_tier. REASONING is historical-only — it was merged into COMPLEX and is never emitted for new requests, but survives in log rows recorded under the old scheme.. One of: SIMPLE, MEDIUM, COMPLEX, REASONING
