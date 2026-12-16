---
title: "Relays: GET /api/relay-logs/stats: parameters (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relay-logs/stats: parameters (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-6.md
  - by-subject/bifrost-api/general/bifrost-api-relays-8.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relay-logs/stats: parameters (cont. 1).

## GET /api/relay-logs/stats: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| session_id | query | no | string | Exact session ID resolved at ingress (x-bf-session-id), as on /api/logs. |
| min_latency | query | no | number | Minimum latency in milliseconds. |
| max_latency | query | no | number | Maximum latency in milliseconds. |
| period | query | no | string | Window resolved on the server, one of 1h, 6h, 24h, 7d, 30d, today, this_week, this_month; any other value is refused with 400. Wins over start_time and end_time, as on /api/logs. |
| timezone | query | no | string | IANA timezone the calendar periods (today, this_week, this_month) are resolved in. |
| search | query | no | string | Free-text match on the path, matched route, model and request ID. Metadata columns only, never bodies. |
| compare_to_previous | query | no | boolean | When true and the window has a start and end, also return the same statistics for the preceding window of equal length as previous, with has_previous_period set. |

## GET /api/relay-logs/stats: responses

Response 200: Aggregated statistics

Content type: application/json. Schema: RelayLogStats

## GET /api/relay-logs/stats: responses (cont. 1)

- total_requests: integer (int64)
- success_count: integer (int64)
- error_count: integer (int64)
- cancelled_count: integer (int64). Calls the caller hung up on, answered with 499, or whose own deadline expired.
- success_rate: number. Percentage of finished calls (success, error, cancelled) that succeeded, as on /api/logs/stats; calls still processing are left out.
- average_latency: number. Milliseconds, over finished calls.
- total_cost: number
- total_units: number
- total_bytes_out: integer (int64). Body bytes forwarded to callers.
- previous: RelayLogStats. The same statistics for the preceding window of equal length. Present only with compare_to_previous=true and a bounded time range.
  - total_requests: integer (int64)
  - success_count: integer (int64)
  - error_count: integer (int64)
  - cancelled_count: integer (int64). Calls the caller hung up on, answered with 499, or whose own deadline expired.
  - success_rate: number. Percentage of finished calls (success, error, cancelled) that succeeded, as on /api/logs/stats; calls still processing are left out.
  - average_latency: number. Milliseconds, over finished calls.
  - total_cost: number
  - total_units: number
  - total_bytes_out: integer (int64). Body bytes forwarded to callers.
  - previous: RelayLogStats. The same statistics for the preceding window of equal length. Present only with compare_to_previous=true and a bounded time range.
    - total_requests: integer (int64)
    - success_count: integer (int64)
    - error_count: integer (int64)
    - cancelled_count: integer (int64). Calls the caller hung up on, answered with 499, or whose own deadline expired.
    - success_rate: number. Percentage of finished calls (success, error, cancelled) that succeeded, as on /api/logs/stats; calls still processing are left out.
    - average_latency: number. Milliseconds, over finished calls.
    - total_cost: number
    - total_units: number
