---
title: "Logging: GET /api/logs/histogram/latency/by-dimension: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/histogram/latency/by-dimension: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-38.md
  - by-subject/bifrost-api/general/bifrost-api-logging-40.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/histogram/latency/by-dimension: responses.

## GET /api/logs/histogram/latency/by-dimension: responses

Response 200: Dimension latency histogram retrieved successfully

Content type: application/json. Schema: object
Dimension-grouped latency histogram result

- buckets: array of object
  - timestamp: string (date-time)
  - by_dimension: object, map of string to object
    - avg_latency: number
    - p90_latency: number
    - p95_latency: number
    - p99_latency: number
    - total_requests: integer (int64)
- bucket_size_seconds: integer (int64)
- dimension: string. Grouping dimension for dimension-aware histograms. Used by the /api/logs/histogram/{cost,tokens,latency}/by-dimension endpoints.. One of: provider, team_id, customer_id, user_id, business_unit_id, project_id, app, user_agent
- dimension_values: array of string

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/histogram/latency/by-provider

Get latency histogram by provider

Returns time-bucketed latency percentiles with provider breakdown.

Operation ID: getLogsProviderLatencyHistogram. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/logs/histogram/latency/by-provider: parameters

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
