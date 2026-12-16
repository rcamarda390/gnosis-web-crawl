---
title: "Logging: GET /api/mcp-logs/histogram/latency: parameters (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/mcp-logs/histogram/latency: parameters (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-86.md
  - by-subject/bifrost-api/general/bifrost-api-logging-88.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/mcp-logs/histogram/latency: parameters (cont. 1).

## GET /api/mcp-logs/histogram/latency: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| end_time | query | no | string (date-time) | End time filter (RFC3339 format). An unparseable value is rejected with 400 unless period is set. |
| period | query | no | string | Time window resolved server-side; takes precedence over start_time and end_time. Sliding periods (1h, 6h, 24h, 7d, 30d) end now. Calendar periods (today, this_week, this_month) start at midnight of the current day, week (Monday) or month in timezone. One of: 1h, 6h, 24h, 7d, 30d, today, this_week, this_month |
| timezone | query | no | string | IANA timezone that calendar periods are measured in (e.g. America/New_York). Empty or unknown values fall back to UTC. Ignored for sliding periods. |
| min_latency | query | no | number | Minimum latency filter (milliseconds) |
| max_latency | query | no | number | Maximum latency filter (milliseconds) |
| content_search | query | no | string | Search in tool arguments and results |

## GET /api/mcp-logs/histogram/latency: responses

Response 200: MCP latency histogram retrieved successfully

Content type: application/json. Schema: object
Time-bucketed latency histogram

- buckets: array of object
  - timestamp: string (date-time)
  - avg_latency: number
  - p90_latency: number
  - p95_latency: number
  - p99_latency: number
  - avg_overhead: number. Average Bifrost overhead in milliseconds (total minus upstream latency). Always 0 for MCP tool calls, which record no overhead.
  - p90_overhead: number. 90th percentile Bifrost overhead in milliseconds. Always 0 for MCP tool calls.
  - p95_overhead: number. 95th percentile Bifrost overhead in milliseconds. Always 0 for MCP tool calls.
  - p99_overhead: number. 99th percentile Bifrost overhead in milliseconds. Always 0 for MCP tool calls.
  - total_requests: integer (int64)
- bucket_size_seconds: integer (int64)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp-logs/histogram/top-tools

Get top MCP tools by call count

Returns the top 10 MCP tools by call count, with cost totals.

Operation ID: getMCPLogsTopTools. Auth: ManagementBearerAuth or BasicAuth.
