---
title: "Logging: GET /api/logs/histogram/tokens/by-dimension: parameters (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/histogram/tokens/by-dimension: parameters (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-50.md
  - by-subject/bifrost-api/general/bifrost-api-logging-52.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/histogram/tokens/by-dimension: parameters (cont. 3).

## GET /api/logs/histogram/tokens/by-dimension: parameters (cont. 3)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| guardrail_rule_ids | query | no | string | Comma-separated list of guardrail rule IDs a recorded guardrail match must name |
| guardrail_profile_ids | query | no | string | Comma-separated list of guardrail profile IDs a recorded guardrail match must name |
| guardrail_phases | query | no | string | Comma-separated list of phases (input, output) a recorded guardrail match must be in |
| metadata_<key> | query | no | string | Filter on custom log metadata. Replace <key> with the metadata key, for example metadata_team=search. Repeat with different keys to require all of them; the value must match exactly. Keys may use letters, digits, ., _ and -, up to 256 characters; other keys are ignored. List the keys in use with GET /api/logs/filterdata?dimensions=metadata_keys. |
| content_search | query | no | string | Search in request/response content |
| request_id | query | no | string | Exact lookup on a log ID (which is the request ID). Takes precedence over the time range — start_time/end_time/period are ignored when it is set. roots_only is ignored too, so an ID naming a fallback child returns that child rather than collapsing it into its root. |

## GET /api/logs/histogram/tokens/by-dimension: responses

Response 200: Dimension token histogram retrieved successfully

Content type: application/json. Schema: object
Dimension-grouped token histogram result

- buckets: array of object
  - timestamp: string (date-time)
  - by_dimension: object, map of string to object
    - prompt_tokens: integer (int64)
    - completion_tokens: integer (int64)
    - total_tokens: integer (int64)
- bucket_size_seconds: integer (int64)
- dimension: string. Grouping dimension for dimension-aware histograms. Used by the /api/logs/histogram/{cost,tokens,latency}/by-dimension endpoints.. One of: provider, team_id, customer_id, user_id, business_unit_id, project_id, app, user_agent
- dimension_values: array of string

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/histogram/tokens/by-provider

Get token histogram by provider

Returns time-bucketed token usage with provider breakdown.

Operation ID: getLogsProviderTokenHistogram. Auth: ManagementBearerAuth or BasicAuth.
