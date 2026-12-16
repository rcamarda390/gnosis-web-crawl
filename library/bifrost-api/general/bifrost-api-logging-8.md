---
title: "Logging: GET /api/logs: responses (cont. 10)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs: responses (cont. 10)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-7.md
  - by-subject/bifrost-api/general/bifrost-api-logging-9.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs: responses (cont. 10).

## GET /api/logs: responses (cont. 10)

- pagination: object. Pagination metadata for list responses
  - limit: integer
  - offset: integer
  - sort_by: string. One of: timestamp, latency, tokens, cost
  - order: string. One of: asc, desc
  - total_count: integer (int64). Total number of items matching the query
- stats: LogStats. Log statistics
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
- has_logs: boolean. Whether any logs exist in the system

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/logs

Delete logs

Deletes logs by their IDs.

Operation ID: deleteLogs. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/logs: request body

Required: yes.

Content type: application/json. Schema: DeleteLogsRequest
Delete logs request

- ids: array of string, required

### DELETE /api/logs: responses

Response 200: Logs deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/app-icons

List custom app logos

Returns the logo uploaded for each custom app label, without the
matching patterns, so dashboards can show logos to viewers who cannot
read the mappings themselves.

Operation ID: listAppIcons. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/logs/app-icons: responses

Response 200: Successful response

Content type: application/json. Schema: object

- icons: array of object, required. One logo per custom app label, taken from the oldest mapping that has one
  - app: string, required. App label the logo belongs to
  - logo: string (byte), required. Base64-encoded logo image
  - logo_mime: string, required. MIME type of logo, for example image/png

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/dashboard

Get consolidated dashboard data

Returns every metric shown on the workspace dashboard in a single
response: overview totals and histograms, provider usage, model rankings,
dimension rankings (team, user, virtual key, customer, business unit), and
MCP usage. Intended for external integrations that want the full dashboard
in one call rather than orchestrating the individual endpoints.

Accepts the same LLM filter parameters as the histogram and rankings
endpoints, plus the MCP filter parameters (tool_names, server_labels)
which apply to the mcp section. Filters are applied once and every
section is computed against the same time window and bucket size. The
request fails as a whole if any section cannot be computed, so the payload
is always complete.

Operation ID: getDashboard. Auth: ManagementBearerAuth or BasicAuth.
