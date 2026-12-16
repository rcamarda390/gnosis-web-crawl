---
title: "Logging: GET /api/mcp-logs/histogram/cost: parameters (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/mcp-logs/histogram/cost: parameters (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-85.md
  - by-subject/bifrost-api/general/bifrost-api-logging-87.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/mcp-logs/histogram/cost: parameters (cont. 1).

## GET /api/mcp-logs/histogram/cost: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| end_time | query | no | string (date-time) | End time filter (RFC3339 format). An unparseable value is rejected with 400 unless period is set. |
| period | query | no | string | Time window resolved server-side; takes precedence over start_time and end_time. Sliding periods (1h, 6h, 24h, 7d, 30d) end now. Calendar periods (today, this_week, this_month) start at midnight of the current day, week (Monday) or month in timezone. One of: 1h, 6h, 24h, 7d, 30d, today, this_week, this_month |
| timezone | query | no | string | IANA timezone that calendar periods are measured in (e.g. America/New_York). Empty or unknown values fall back to UTC. Ignored for sliding periods. |
| min_latency | query | no | number | Minimum latency filter (milliseconds) |
| max_latency | query | no | number | Maximum latency filter (milliseconds) |
| content_search | query | no | string | Search in tool arguments and results |

## GET /api/mcp-logs/histogram/cost: responses

Response 200: MCP cost histogram retrieved successfully

Content type: application/json. Schema: object
Time-bucketed MCP cost histogram

- buckets: array of object
  - timestamp: string (date-time)
  - total_cost: number
- bucket_size_seconds: integer (int64)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp-logs/histogram/latency

Get MCP tool call latency histogram

Returns time-bucketed latency percentiles (avg, p90, p95, p99) of finished MCP tool calls, in the
shape of /api/logs/histogram/latency. MCP tool calls record no Bifrost overhead, so the overhead
fields are always 0.

Operation ID: getMCPLogsLatencyHistogram. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/mcp-logs/histogram/latency: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| tool_names | query | no | string | Comma-separated list of tool names to filter by |
| server_labels | query | no | string | Comma-separated list of server labels to filter by |
| status | query | no | string | Comma-separated list of statuses to filter by. Values: processing, success, error, cancelled, input_required (for example success,error). |
| virtual_key_ids | query | no | string | Comma-separated list of virtual key IDs to filter by |
| llm_request_ids | query | no | string | Comma-separated list of LLM request IDs to filter by |
| user_ids | query | no | string | Comma-separated list of user IDs to filter by |
| team_ids | query | no | string | Comma-separated list of team IDs to filter by |
| customer_ids | query | no | string | Comma-separated list of customer IDs to filter by |
| business_unit_ids | query | no | string | Comma-separated list of business unit IDs to filter by |
| project_ids | query | no | string | Comma-separated list of project IDs to filter by |
| device_ids | query | no | string | Comma-separated list of device IDs to filter by |
| agent_names | query | no | string | Comma-separated list of registered agent names whose context IDs correlate the matching logs |
| session_id | query | no | string | Exact Bifrost session ID used for request correlation |
| agent_correlation_id | query | no | string | Exact caller-supplied agent correlation ID (the x-bf-agent-correlation-id request header) |
| user_agents | query | no | string | Raw User-Agent strings to filter by. Send a JSON array so values containing commas survive intact; a plain comma-separated list is also accepted. |
| apps | query | no | string | Detected client apps to filter by. Send a JSON array of strings or a comma-separated list. |
| start_time | query | no | string (date-time) | Start time filter (RFC3339 format). An unparseable value is rejected with 400 unless period is set. |
