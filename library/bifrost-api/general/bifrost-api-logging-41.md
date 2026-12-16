---
title: "Logging: GET /api/logs/histogram/latency/by-provider: parameters (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/histogram/latency/by-provider: parameters (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-40.md
  - by-subject/bifrost-api/general/bifrost-api-logging-42.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/histogram/latency/by-provider: parameters (cont. 3).

## GET /api/logs/histogram/latency/by-provider: parameters (cont. 3)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| guardrail_phases | query | no | string | Comma-separated list of phases (input, output) a recorded guardrail match must be in |
| metadata_<key> | query | no | string | Filter on custom log metadata. Replace <key> with the metadata key, for example metadata_team=search. Repeat with different keys to require all of them; the value must match exactly. Keys may use letters, digits, ., _ and -, up to 256 characters; other keys are ignored. List the keys in use with GET /api/logs/filterdata?dimensions=metadata_keys. |
| content_search | query | no | string | Search in request/response content |
| request_id | query | no | string | Exact lookup on a log ID (which is the request ID). Takes precedence over the time range — start_time/end_time/period are ignored when it is set. roots_only is ignored too, so an ID naming a fallback child returns that child rather than collapsing it into its root. |

## GET /api/logs/histogram/latency/by-provider: responses

Response 200: Successful response

Content type: application/json. Schema: object
Time-bucketed latency histogram with provider breakdown

- buckets: array of object
  - timestamp: string (date-time)
  - by_provider: object, map of string to object. Latency breakdown by provider name
    - avg_latency: number
    - p90_latency: number
    - p95_latency: number
    - p99_latency: number
    - total_requests: integer (int64)
- bucket_size_seconds: integer (int64)
- providers: array of string

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/histogram/models

Get model usage histogram

Returns time-bucketed model usage with success/error breakdown.
Series are keyed by wire model. With group_by=model they are keyed by
canonical model name, falling back to the wire model.

Operation ID: getLogsModelHistogram. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/logs/histogram/models: parameters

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
| model_router_ids | query | no | string | Comma-separated list of model router IDs. Matches requests a model router took. |
| routing_engine_used | query | no | string | Comma-separated list of routing engines to filter by (governance, routing-rule, loadbalancing, model-catalog, circuit-breaker, session-affinity, core) |
| start_time | query | no | string (date-time) | Start time filter (RFC3339 format) |
| end_time | query | no | string (date-time) | End time filter (RFC3339 format) |
| period | query | no | string | Time window resolved server-side; takes precedence over start_time and end_time. Sliding periods (1h, 6h, 24h, 7d, 30d) end now. Calendar periods (today, this_week, this_month) start at midnight of the current day, week (Monday) or month in timezone. One of: 1h, 6h, 24h, 7d, 30d, today, this_week, this_month |
