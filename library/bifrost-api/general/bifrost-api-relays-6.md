---
title: "Relays: GET /api/relay-logs/histogram: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relay-logs/histogram: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-5.md
  - by-subject/bifrost-api/general/bifrost-api-relays-7.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relay-logs/histogram: responses.

## GET /api/relay-logs/histogram: responses

Response 200: Time-bucketed call volume and cost

Content type: application/json. Schema: RelayHistogramResult

- buckets: array of RelayHistogramBucket
  - timestamp: string (date-time)
  - count: integer (int64)
  - success: integer (int64)
  - error: integer (int64)
  - cancelled: integer (int64). Calls the caller hung up on.
  - cost: number
  - avg_latency: number. Mean latency of the bucket's calls, milliseconds; 0 when nothing was timed.
  - units: number. Billed units in the bucket.
  - bytes_out: integer (int64). Body bytes forwarded in the bucket.
- bucket_size_seconds: integer (int64)

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable. Schema: BifrostError

## GET /api/relay-logs/stats

Get relay log statistics

Aggregates the rows matching the same filters as GET /api/relay-logs. Requires the logs store; returns 503 when it is unavailable.

Operation ID: getRelayLogsStats. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/relay-logs/stats: parameters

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
