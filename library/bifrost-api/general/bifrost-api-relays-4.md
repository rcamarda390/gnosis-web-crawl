---
title: "Relays: DELETE /api/relay-logs"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: DELETE /api/relay-logs."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-3.md
  - by-subject/bifrost-api/general/bifrost-api-relays-5.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: DELETE /api/relay-logs.

## DELETE /api/relay-logs

Delete relay logs

Deletes relay log rows by ID, together with the job rows that settle them. Requires the logs store; returns 503 when it is unavailable.

Operation ID: deleteRelayLogs. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/relay-logs: request body

Required: yes.

Content type: application/json. Schema: DeleteRelayLogsRequest

- ids: array of string, required. IDs of the log rows to delete. Job rows that settle a deleted call are deleted with it.

### DELETE /api/relay-logs: responses

Response 200: Rows deleted

Content type: application/json. Schema: DeleteRelayLogsResponse

- deleted: integer. Number of IDs submitted.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable. Schema: BifrostError

## GET /api/relay-logs/filterdata

Get relay log filter values

Returns the distinct values seen in Relay Logs for each requested dimension, up to 100 per dimension.
Omit dimensions to return every dimension. Requires the logs store; returns 503 when it is unavailable.

Operation ID: getRelayLogsFilterData. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/relay-logs/filterdata: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| dimensions | query | no | string | Comma-separated subset of relay_names, methods, apps, virtual_keys, users, teams, customers, business_units, projects. Omit to return all dimensions. |
| q | query | no | string | Search text; only values matching it are returned. |

### GET /api/relay-logs/filterdata: responses

Response 200: Available filter values

Content type: application/json. Schema: RelayFilterData
Distinct values per dimension. A dimension that was not requested is omitted.

- relay_names: array of string
- methods: array of string
- apps: array of string
- virtual_keys: array of RelayFilterOption
  - id: string, required
  - name: string, required
- users: array of RelayFilterOption
  - (fields of RelayFilterOption listed above)
- teams: array of RelayFilterOption
  - (fields of RelayFilterOption listed above)
- customers: array of RelayFilterOption
  - (fields of RelayFilterOption listed above)
- business_units: array of RelayFilterOption
  - (fields of RelayFilterOption listed above)
- projects: array of RelayFilterOption
  - (fields of RelayFilterOption listed above)

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Logs store is unavailable. Schema: BifrostError

## GET /api/relay-logs/histogram

Get relay log histogram

Buckets the rows matching the same filters as GET /api/relay-logs by time, with counts per status and cost per bucket. Requires the logs store; returns 503 when it is unavailable.

Operation ID: getRelayLogsHistogram. Auth: ManagementBearerAuth or BasicAuth.
