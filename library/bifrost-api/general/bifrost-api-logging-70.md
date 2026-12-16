---
title: "Logging: GET /api/logs/stats: parameters (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/stats: parameters (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-69.md
  - by-subject/bifrost-api/general/bifrost-api-logging-71.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/stats: parameters (cont. 3).

## GET /api/logs/stats: parameters (cont. 3)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| metadata_<key> | query | no | string | Filter on custom log metadata. Replace <key> with the metadata key, for example metadata_team=search. Repeat with different keys to require all of them; the value must match exactly. Keys may use letters, digits, ., _ and -, up to 256 characters; other keys are ignored. List the keys in use with GET /api/logs/filterdata?dimensions=metadata_keys. |
| content_search | query | no | string | Search in request/response content |
| request_id | query | no | string | Exact lookup on a log ID (which is the request ID). Takes precedence over the time range — start_time/end_time/period are ignored when it is set. roots_only is ignored too, so an ID naming a fallback child returns that child rather than collapsing it into its root. |
| compare_to_previous | query | no | boolean | When true, also return the same statistics for the immediately preceding window of equal length, so callers can render change-vs-previous-period. Requires a bounded window (start_time and end_time, or period); an unbounded all-time filter has no preceding window, and the response then omits previous with has_previous_period false. A failure to compute the previous period degrades to has_previous_period false rather than failing the request. Default: false |

## GET /api/logs/stats: responses

Response 200: Successful response

Content type: application/json. Schema: LogStatsResponse
Log statistics for the requested window. The current period's fields are at the top level, so a request without compare_to_previous returns exactly the LogStats shape.

## GET /api/logs/stats: responses (cont. 1)

- total_requests: integer (int64), required
- total_tokens: integer (int64), required
- total_cost: number, required
- average_latency: number, required
- success_rate: number, required. Percentage of completed provider attempts that succeeded
- user_facing_success_rate: number, required. Percentage of user requests that ultimately succeeded, counting fallback chains as one request
- user_facing_total_requests: integer (int64), required. Count of root requests used as the denominator for user_facing_success_rate
- cache_hit_rate_total_requests: integer (int64). Completed requests used as the local-cache hit-rate denominator
- direct_cache_hits: integer (int64). Number of direct local-cache hits
- semantic_cache_hits: integer (int64). Number of semantic local-cache hits
- has_previous_period: boolean. True when previous is populated. False when the comparison was not requested, the window is unbounded, or the previous-period query failed.
- previous: LogStats. The same statistics for the preceding window of equal length, ending immediately before the requested window starts. Present only when compare_to_previous is true and has_previous_period is true.
  - total_requests: integer (int64), required
  - total_tokens: integer (int64), required
  - total_cost: number, required
  - average_latency: number, required
  - success_rate: number, required. Percentage of completed provider attempts that succeeded
  - user_facing_success_rate: number, required. Percentage of user requests that ultimately succeeded, counting fallback chains as one request
  - user_facing_total_requests: integer (int64), required. Count of root requests used as the denominator for user_facing_success_rate
  - cache_hit_rate_total_requests: integer (int64). Completed requests used as the local-cache hit-rate denominator
  - direct_cache_hits: integer (int64). Number of direct local-cache hits
  - semantic_cache_hits: integer (int64). Number of semantic local-cache hits

## GET /api/logs/stats: responses (cont. 2)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
