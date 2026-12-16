---
title: "Logging: GET /api/mcp-logs/stats: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/mcp-logs/stats: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-89.md
  - by-subject/bifrost-api/general/bifrost-api-logging-91.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/mcp-logs/stats: responses.

## GET /api/mcp-logs/stats: responses

Response 200: Successful response

Content type: application/json. Schema: object and object
MCP tool log statistics for the requested window. The current period's fields are at the top level, so a request without compare_to_previous returns exactly the MCPToolLogStats shape.

- total_executions: integer. Total number of tool executions, including calls still running
- success_count: integer. Finished calls that succeeded
- error_count: integer. Finished calls that failed
- cancelled_count: integer. Finished calls the caller cancelled
- success_rate: number. Percentage of finished calls (succeeded, failed or cancelled) that succeeded, as on the LLM logs stats
- average_latency: number. Average execution latency in milliseconds, over finished calls
- total_cost: number. Total cost in dollars of finished calls
- has_previous_period: boolean. True when previous is populated. False when the comparison was not requested, the window is unbounded, or the previous-period query failed.
- previous: object. The same statistics for the preceding window of equal length, ending immediately before the requested window starts. Present only when compare_to_previous is true and has_previous_period is true.
  - total_executions: integer. Total number of tool executions, including calls still running
  - success_count: integer. Finished calls that succeeded
  - error_count: integer. Finished calls that failed
  - cancelled_count: integer. Finished calls the caller cancelled
  - success_rate: number. Percentage of finished calls (succeeded, failed or cancelled) that succeeded, as on the LLM logs stats
  - average_latency: number. Average execution latency in milliseconds, over finished calls
  - total_cost: number. Total cost in dollars of finished calls

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp-logs/{id}

Get MCP tool log by ID

Retrieves a single MCP tool execution log by ID, including hydrated object-storage payloads when configured.

Operation ID: getMCPLogById. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/mcp-logs/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP tool log ID |
