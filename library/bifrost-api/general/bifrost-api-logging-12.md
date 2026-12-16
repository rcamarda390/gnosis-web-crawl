---
title: "Logging: GET /api/logs/dashboard: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/dashboard: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-11.md
  - by-subject/bifrost-api/general/bifrost-api-logging-13.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/dashboard: responses (cont. 3).

## GET /api/logs/dashboard: responses (cont. 3)

  - latency: object. Time-bucketed latency histogram with provider breakdown
    - buckets: array of object
      - timestamp: string (date-time)
      - by_provider: object, map of string to object. Latency breakdown by provider name
    - bucket_size_seconds: integer (int64)
    - providers: array of string
- model_rankings: object. Model Rankings tab data
  - rankings: object. Models ranked by usage with trend comparison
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
  - histogram: object. Time-bucketed model usage histogram
    - buckets: array of object
      - timestamp: string (date-time)
      - by_model: object, map of string to object. Usage breakdown by model name
    - bucket_size_seconds: integer (int64)
    - models: array of string
- dimension_rankings: object, map of string to object. Ranking tables keyed by dimension (team, user, virtual_key, customer, business_unit, project, app, user_agent); each value is that dimension's rankings.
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

## GET /api/logs/dashboard: responses (cont. 4)

  - dimension: string. Entity used to group dimension rankings. One of: team, customer, business_unit, project, user, virtual_key, app, user_agent, model_router, complexity_tier
  - total_actual_requests: integer (int64). Distinct request count over the attributed population. Only set for fan-out dimensions (team, customer, business_unit) on Postgres.
  - total_attributed_requests: integer (int64). Requests credited to every dimension value they touch; the sum can exceed the real request count. Only set for fan-out dimensions.
- mcp: object. MCP usage tab metrics
  - volume: object. Time-bucketed MCP tool call volume histogram
    - buckets: array of object
      - timestamp: string (date-time)
      - count: integer (int64)
      - success: integer (int64)
      - error: integer (int64)
      - cancelled: integer (int64). Calls the caller cancelled
    - bucket_size_seconds: integer (int64)
  - cost: object. Time-bucketed MCP cost histogram
    - buckets: array of object
      - timestamp: string (date-time)
      - total_cost: number
    - bucket_size_seconds: integer (int64)
  - top_tools: object. Top MCP tools by call count (limit 10)
    - tools: array of object
      - tool_name: string
      - count: integer (int64)
      - cost: number

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/dropped

Get dropped requests count

Returns the number of dropped requests.

Operation ID: getDroppedRequests. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/logs/dropped: responses

Response 200: Successful response

Content type: application/json. Schema: object
Dropped requests response

- dropped_requests: integer (int64)

## GET /api/logs/filterdata

Get available filter data

Returns the distinct values each filter dimension offers, drawn from the logs of roughly the last month.

Operation ID: getAvailableFilterData. Auth: ManagementBearerAuth or BasicAuth.
