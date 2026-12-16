---
title: "Logging: GET /api/logs/rankings/by-dimension: parameters (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/rankings/by-dimension: parameters (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-57.md
  - by-subject/bifrost-api/general/bifrost-api-logging-59.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/rankings/by-dimension: parameters (cont. 3).

## GET /api/logs/rankings/by-dimension: parameters (cont. 3)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| guardrail_profile_ids | query | no | string | Comma-separated list of guardrail profile IDs a recorded guardrail match must name |
| guardrail_phases | query | no | string | Comma-separated list of phases (input, output) a recorded guardrail match must be in |
| metadata_<key> | query | no | string | Filter on custom log metadata. Replace <key> with the metadata key, for example metadata_team=search. Repeat with different keys to require all of them; the value must match exactly. Keys may use letters, digits, ., _ and -, up to 256 characters; other keys are ignored. List the keys in use with GET /api/logs/filterdata?dimensions=metadata_keys. |
| content_search | query | no | string | Search in request/response content |
| request_id | query | no | string | Exact lookup on a log ID (which is the request ID). Takes precedence over the time range — start_time/end_time/period are ignored when it is set. roots_only is ignored too, so an ID naming a fallback child returns that child rather than collapsing it into its root. |
| limit | query | no | integer | Maximum number of ranked rows to return. Defaults to 100. Ignored when all=true. Default: 100 |
| all | query | no | boolean | When true, returns every ranked entity with no row cap. Intended for exports (CSV / PDF), which must not be truncated. Default: false |

## GET /api/logs/rankings/by-dimension: responses

Response 200: Dimension rankings retrieved successfully

Content type: application/json. Schema: object
Dimension values ranked by usage with trend comparison

- rankings: array of object and object
  - id: string
  - name: string
  - total_requests: integer (int64)
  - total_tokens: integer (int64)
  - total_cost: number
  - trend: object. Percentage change versus the previous comparable period
    - has_previous_period: boolean
    - requests_trend: number
    - tokens_trend: number
    - cost_trend: number
- dimension: string. Entity used to group dimension rankings. One of: team, customer, business_unit, project, user, virtual_key, app, user_agent, model_router, complexity_tier
- total_actual_requests: integer (int64). Distinct request count over the attributed population. Only set for fan-out dimensions (team, customer, business_unit) on Postgres.
- total_attributed_requests: integer (int64). Requests credited to every dimension value they touch; the sum can exceed the real request count. Only set for fan-out dimensions.

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/logs/recalculate-cost

Recalculate log costs

Starts an asynchronous background job that recalculates log costs in batches.
The returned payload is a job status object that can be polled via the status endpoint.

Recalculation updates the cost fields on matching log records only. It does not
retroactively debit, credit, or otherwise adjust governance budget usage. Governance
budgets retain the usage recorded when each request was originally processed.

Operation ID: recalculateLogCosts. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/logs/recalculate-cost: request body

Required: no.

Content type: application/json. Schema: RecalculateCostRequest
Recalculate cost request
