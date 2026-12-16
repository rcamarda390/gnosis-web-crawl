---
title: "Logging: GET /api/logs: parameters (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs: parameters (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-2.md
  - by-subject/bifrost-api/general/bifrost-api-logging-4.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs: parameters (cont. 3).

## GET /api/logs: parameters (cont. 3)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| metadata_<key> | query | no | string | Filter on custom log metadata. Replace <key> with the metadata key, for example metadata_team=search. Repeat with different keys to require all of them; the value must match exactly. Keys may use letters, digits, ., _ and -, up to 256 characters; other keys are ignored. List the keys in use with GET /api/logs/filterdata?dimensions=metadata_keys. |
| content_search | query | no | string | Search in request/response content |
| request_id | query | no | string | Exact lookup on a log ID (which is the request ID). Takes precedence over the time range — start_time/end_time/period are ignored when it is set. roots_only is ignored too, so an ID naming a fallback child returns that child rather than collapsing it into its root. |
| roots_only | query | no | boolean | Hide rows whose parent_request_id points at another row matching the same filters, so each fallback chain lists as its root request. The root carries child_count, children_cost and children_tokens for the rows it hides. Ignored when parent_request_id or request_id is set. Default: false |
| group_sessions | query | no | boolean | Collapse every row sharing a session_id onto that session's earliest root request, which carries session_child_count, session_total_cost and session_total_tokens. Requires roots_only=true, and is ignored when session_id, parent_request_id or request_id is set. Sorting orders the collapsed rows by the root row's own value, not by the session total. Default: false |
| limit | query | no | integer | Number of logs to return (default 50, max 1000) Default: 50 |
| offset | query | no | integer | Number of logs to skip Default: 0 |
| sort_by | query | no | string | Field to sort by One of: timestamp, latency, tokens, cost Default: "timestamp" |
| order | query | no | string | Sort order One of: asc, desc Default: "desc" |

## GET /api/logs: responses

Response 200: Successful response

Content type: application/json. Schema: SearchLogsResponse
Search logs response

## GET /api/logs: responses (cont. 1)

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
