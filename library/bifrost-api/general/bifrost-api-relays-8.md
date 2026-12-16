---
title: "Relays: GET /api/relay-logs/stats: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relay-logs/stats: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-7.md
  - by-subject/bifrost-api/general/bifrost-api-relays-9.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relay-logs/stats: responses (cont. 2).

## GET /api/relay-logs/stats: responses (cont. 2)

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
      - has_previous_period: boolean. Whether previous was computed.
    - has_previous_period: boolean. Whether previous was computed.
  - has_previous_period: boolean. Whether previous was computed.
- has_previous_period: boolean. Whether previous was computed.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable. Schema: BifrostError

## GET /api/relay-logs/top-endpoints

Get top relays

Ranks relays by call count over the rows matching the same filters as GET /api/relay-logs. Requires the logs store; returns 503 when it is unavailable.

Operation ID: getRelayLogsTopEndpoints. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/relay-logs/top-endpoints: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| relay_names | query | no | string | Relay names to filter by. Accepts repeated parameters or comma-separated values. |
| methods | query | no | string | HTTP methods to filter by. Accepts repeated parameters or comma-separated values. |
| status | query | no | string | Statuses to filter by (success, error, cancelled). Accepts repeated parameters or comma-separated values. |
| kinds | query | no | string | Row kinds to filter by (call, job). Accepts repeated parameters or comma-separated values. |
| virtual_key_ids | query | no | string | Virtual key IDs to filter by. Accepts repeated parameters or comma-separated values. |
| user_ids | query | no | string | User IDs to filter by. Accepts repeated parameters or comma-separated values. |
| team_ids | query | no | string | Team IDs to filter by. Accepts repeated parameters or comma-separated values. |
| customer_ids | query | no | string | Customer IDs to filter by. Accepts repeated parameters or comma-separated values. |
| business_unit_ids | query | no | string | Business unit IDs to filter by. Accepts repeated parameters or comma-separated values. |
| project_ids | query | no | string | Project IDs to filter by. Accepts repeated parameters or comma-separated values. |
| apps | query | no | string | Client applications (as detected from the User-Agent) to filter by. Accepts repeated parameters or comma-separated values. |
| billable | query | no | boolean | Keep only billable (true) or non-billable (false) calls. |
| start_time | query | no | string (date-time) | Start of the time range (RFC3339). |
| end_time | query | no | string (date-time) | End of the time range (RFC3339). |
| min_cost | query | no | number | Minimum cost in USD. |
| max_cost | query | no | number | Maximum cost in USD. |
| request_id | query | no | string | Exact request ID. |
| job_id | query | no | string | Exact upstream job ID. |
