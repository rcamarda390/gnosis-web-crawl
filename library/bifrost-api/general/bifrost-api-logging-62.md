---
title: "Logging: GET /api/logs/search: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/search: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-61.md
  - by-subject/bifrost-api/general/bifrost-api-logging-63.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/search: parameters.

## GET /api/logs/search: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| query | query | yes | array of string | A phrasing of what to look for. Repeat the parameter for up to 5 phrasings. |
| limit | query | no | integer | Matches to return, at most 25. Defaults to, and is capped by, Warp's configured semantic search limit. |
| providers | query | no | string | Comma-separated list of providers to filter by |
| models | query | no | string | Comma-separated list of models to filter by |
| status | query | no | string | Comma-separated list of statuses to filter by |
| virtual_key_ids | query | no | string | Comma-separated list of virtual key IDs to filter by |
| team_ids | query | no | string | Comma-separated list of team IDs to filter by |
| customer_ids | query | no | string | Comma-separated list of customer IDs to filter by |
| user_ids | query | no | string | Comma-separated list of user IDs to filter by |
| business_unit_ids | query | no | string | Comma-separated list of business unit IDs to filter by |
| start_time | query | no | string (date-time) | Start time filter (RFC3339 format) |
| end_time | query | no | string (date-time) | End time filter (RFC3339 format) |
| period | query | no | string | Time window resolved server-side; takes precedence over start_time and end_time. Sliding periods (1h, 6h, 24h, 7d, 30d) end now. Calendar periods (today, this_week, this_month) start at midnight of the current day, week (Monday) or month in timezone. One of: 1h, 6h, 24h, 7d, 30d, today, this_week, this_month |
| timezone | query | no | string | IANA timezone that calendar periods are measured in (e.g. America/New_York). Empty or unknown values fall back to UTC. Ignored for sliding periods. |
| min_latency | query | no | number | Minimum latency filter |
| max_latency | query | no | number | Maximum latency filter |
| min_cost | query | no | number | Minimum cost filter |
| max_cost | query | no | number | Maximum cost filter |

## GET /api/logs/search: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| apps | query | no | string | Detected client apps to filter by. Send a JSON array of strings or a comma-separated list. |
| session_id | query | no | string | Exact Bifrost session ID used for key stickiness and request correlation |
| content_search | query | no | string | Search in request/response content |

## GET /api/logs/search: responses

Response 200: Successful response

Content type: application/json. Schema: object
Logged conversations matching a search by meaning, best match first

- rows: array of object, required
  - score: number, required. Warp similarity of the row's best-matching phrasing, on a 0-1 scale, (1 + cosine) / 2
  - id: string, required
  - timestamp: string (date-time), required
  - provider: string, required
  - model: string, required
  - status: string, required
  - latency_ms: number
  - input_tokens: integer
  - output_tokens: integer
  - cost: number
  - virtual_key_name: string
  - user_id: string
  - error_message: string
  - error_type: string
  - error_code: string
  - status_code: integer
  - routing_rule: string
  - provider_key: string
  - alias: string
  - complexity_tier: string
  - tool_calls: array of string
  - content: string. A preview of the request and response content
  - link: string. Dashboard path that opens this log
- returned: integer, required. Number of rows returned
- threshold: number, required. The Warp similarity a row had to reach to be returned, on the same 0-1 scale as score

Response 400: No query, a query over 2000 characters, more than 5 queries, a limit outside 1-25, or a log filter search by meaning cannot apply. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Semantic search is not available because Warp, its embedding model or its log index is not set up. Schema: BifrostError
