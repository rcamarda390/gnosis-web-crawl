---
title: "Logging: GET /api/logs/histogram/cost/by-dimension"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/histogram/cost/by-dimension."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-30.md
  - by-subject/bifrost-api/general/bifrost-api-logging-32.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/histogram/cost/by-dimension.

## GET /api/logs/histogram/cost/by-dimension

Get cost histogram by dimension

Returns time-bucketed cost data grouped by an arbitrary dimension
(provider, team_id, customer_id, user_id, business_unit_id,
project_id, app, user_agent). The dimension is supplied via the
required dimension query parameter.

Operation ID: getLogsDimensionCostHistogram. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/logs/histogram/cost/by-dimension: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| dimension | query | yes | string | Grouping dimension One of: provider, team_id, customer_id, user_id, business_unit_id, project_id, app, user_agent |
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

## GET /api/logs/histogram/cost/by-dimension: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| period | query | no | string | Time window resolved server-side; takes precedence over start_time and end_time. Sliding periods (1h, 6h, 24h, 7d, 30d) end now. Calendar periods (today, this_week, this_month) start at midnight of the current day, week (Monday) or month in timezone. One of: 1h, 6h, 24h, 7d, 30d, today, this_week, this_month |
| timezone | query | no | string | IANA timezone that calendar periods are measured in (e.g. America/New_York). Empty or unknown values fall back to UTC. Ignored for sliding periods. |
| min_latency | query | no | number | Minimum latency filter |
| max_latency | query | no | number | Maximum latency filter |
| min_tokens | query | no | integer | Minimum tokens filter |
| max_tokens | query | no | integer | Maximum tokens filter |
| min_cost | query | no | number | Minimum cost filter |
| max_cost | query | no | number | Maximum cost filter |
| missing_cost_only | query | no | boolean | Only show logs with missing cost |
| aliases | query | no | string | Comma-separated list of model aliases to filter by |
| parent_request_id | query | no | string | Parent request ID to filter by |
| team_ids | query | no | string | Comma-separated list of team IDs to filter by |
| customer_ids | query | no | string | Comma-separated list of customer IDs to filter by |
| user_ids | query | no | string | Comma-separated list of user IDs to filter by |
| business_unit_ids | query | no | string | Comma-separated list of business unit IDs to filter by |
| stop_reasons | query | no | string | Comma-separated list of stop reasons to filter by |
| tool_call_names | query | no | string | Comma-separated list of function names. Matches requests whose response called any of them, using the persisted tool_call_names metadata on the log row. Names are recorded even when content logging is disabled and stay on the row in hybrid storage mode; the call arguments are not. |
