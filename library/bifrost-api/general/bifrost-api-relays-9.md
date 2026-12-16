---
title: "Relays: GET /api/relay-logs/top-endpoints: parameters (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relay-logs/top-endpoints: parameters (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-8.md
  - by-subject/bifrost-api/general/bifrost-api-relays-10.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relay-logs/top-endpoints: parameters (cont. 1).

## GET /api/relay-logs/top-endpoints: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| search | query | no | string | Free-text match on the path, matched route, model and request ID. Metadata columns only, never bodies. |
| limit | query | no | integer | Number of relays to return (default 10, max 1000) Default: 10 |

## GET /api/relay-logs/top-endpoints: responses

Response 200: Relays ranked by call count

Content type: application/json. Schema: RelayTopEndpointsResult

- endpoints: array of RelayTopEndpoint
  - relay_name: string
  - count: integer (int64)
  - error_count: integer (int64)
  - cost: number
  - average_latency: number. Milliseconds.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable. Schema: BifrostError

## GET /api/relay-logs/{id}

Get relay log by ID

Returns one relay log row, including request and response bodies and headers when content logging kept them. Requires the logs store; returns 503 when it is unavailable.

Operation ID: getRelayLogById. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/relay-logs/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Relay log ID |

## GET /api/relay-logs/{id}: responses

Response 200: The relay log

Content type: application/json. Schema: RelayLog
One relayed call, or the job row a relayed call started.

## GET /api/relay-logs/{id}: responses (cont. 1)

- id: string, required
- timestamp: string (date-time), required
- created_at: string (date-time), required
- relay_name: string, required
- kind: string, required. One of: call, job
- method: string, required
- path: string, required
- route_path: string. The matched route's path glob. Absent when no route matched.
- status: string, required. One of: success, error, cancelled
- status_code: integer, required
- streamed: boolean, required
- billable: boolean, required
- model: string
- latency: number. Milliseconds from the pre-hooks to the end of the reply.
- upstream_latency: number. Milliseconds blocked on the upstream socket. Absent when unmeasured.
- overhead_latency: number. Bifrost overhead in milliseconds - total minus upstream. Absent when unmeasured.
- overhead_breakdown: array of RelayOverheadBucket. Where the overhead was spent, by component.
  - name: string, required. Component the time was spent in, for example plugin.governance or core.
  - duration_us: number, required
- bytes_out: integer (int64), required. Response body bytes forwarded to the caller.
- cost: number. USD charged to budgets.
- cost_per_request: number
- cost_per_unit: number
- extracted_cost: number
- units: number
- billed_units: number
- input_tokens: integer
- output_tokens: integer
- total_tokens: integer
- job_id: string
- job_status: string
- parent_log_id: string. On a job row, the id of the start call's log.
- job_debug: object. On a job row, how Bifrost followed the job. Poll replies are not stored.
  - outcome: string. How the job ended. failed is a $0 settlement; unpriced has a blank cost.. One of: succeeded, failed, unpriced
  - polls: integer. Status checks Bifrost sent.
  - last_status: string. The job status last read from a reply.
  - last_http_status: integer. HTTP status of the poll that ended the job.
  - last_error: string. Why the job ended unpriced.
