---
title: "Logging: GET /api/logs/rankings: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/rankings: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-55.md
  - by-subject/bifrost-api/general/bifrost-api-logging-57.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/rankings: responses.

## GET /api/logs/rankings: responses

Response 200: Model rankings retrieved successfully

Content type: application/json. Schema: object
Models ranked by usage with trend comparison

- rankings: array of object and object
  - model: string. Wire model, or the canonical model name when group_by=model
  - canonical_model_name: string. Canonical model name from the key alias config, when set
  - provider: string. Empty when group_by=model
  - providers: array of string. Sorted providers that served this model; set only when group_by=model
  - total_requests: integer (int64)
  - success_count: integer (int64)
  - success_rate: number
  - total_tokens: integer (int64)
  - total_cost: number
  - avg_latency: number
  - trend: object. Percentage change versus the previous comparable period
    - has_previous_period: boolean
    - requests_trend: number
    - tokens_trend: number
    - cost_trend: number
    - latency_trend: number

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/rankings/by-dimension

Get rankings by governance dimension

Returns the entities of one governance dimension ranked by spend, tokens
and request volume, with trend percentages versus the previous comparable
period. Requests carrying no value for the dimension are reported under an
Unassigned entry rather than dropped, so the rows reconcile with real
traffic.

Note that the accepted dimension values differ from the ones the
/by-dimension histogram endpoints take: rankings use project where the
histograms use project_id.

Operation ID: getDimensionRankings. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/logs/rankings/by-dimension: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| dimension | query | yes | string | The governance dimension to rank by. One of: team, customer, business_unit, project, user, virtual_key, app, user_agent, model_router, complexity_tier |
| providers | query | no | string | Comma-separated list of providers to filter by |
| models | query | no | string | Comma-separated list of models to filter by |
| aliases | query | no | string | Comma-separated list of model aliases to filter by |
| status | query | no | string | Comma-separated list of statuses to filter by |
| objects | query | no | string | Comma-separated list of object types to filter by |
| selected_key_ids | query | no | string | Comma-separated list of selected key IDs to filter by |
| virtual_key_ids | query | no | string | Comma-separated list of virtual key IDs to filter by |
| team_ids | query | no | string | Comma-separated list of team IDs to filter by |
| customer_ids | query | no | string | Comma-separated list of customer IDs to filter by |
| user_ids | query | no | string | Comma-separated list of user IDs to filter by |
| business_unit_ids | query | no | string | Comma-separated list of business unit IDs to filter by |
| project_ids | query | no | string | Comma-separated list of project IDs to filter by |
| topic_ids | query | no | string | Comma-separated list of Warp topic IDs to filter by: the requests Warp filed under any of them, as its list_topics tool reports them. A topic merged into one of these counts as it. Requests Warp has not indexed never match. |
| routing_rule_ids | query | no | string | Comma-separated list of routing rule IDs to filter by |
| model_router_ids | query | no | string | Comma-separated list of model router IDs. Matches requests a model router took. |
