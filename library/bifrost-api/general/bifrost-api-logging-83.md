---
title: "Logging: GET /api/mcp-logs: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/mcp-logs: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-82.md
  - by-subject/bifrost-api/general/bifrost-api-logging-84.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/mcp-logs: responses (cont. 2).

## GET /api/mcp-logs: responses (cont. 2)

      - key_statuses: array of object. Per-key results, for requests that ran on every key such as listing models
      - fallback_attempts: array of object. Set when the primary and every fallback failed and the primary's error was returned: what became of each fallback, in chain order. A fallback refused before reaching its provider (for example by a virtual key that does not allow it) is only visible here.
      - mcp_auth_required: object. Set when a per-user MCP tool needs the caller to complete an inline auth flow
      - billed_usage: BifrostLLMUsage. Token usage information
  - latency: number. Execution time in milliseconds
  - cost: number. Cost in dollars for this tool execution
  - status: string. Execution status. One of: processing, success, error
  - metadata: object. Custom metadata captured from request headers (configured via logging_headers or x-bf-lh-* prefix)
  - plugin_logs: string. JSON-serialized plugin log entries grouped by plugin name
  - redaction_mapping: object. Phase-scoped placeholder-to-original-value mappings for reversible MCP redactions. Present only on log detail responses when the caller has Logs:Reveal.
    - input: object, map of string to string
    - output: object, map of string to string
  - created_at: string (date-time). When the log entry was created
  - virtual_key: object. Full virtual key object (populated when virtual_key_id is set)
- pagination: object
  - limit: integer
  - offset: integer
  - sort_by: string
  - order: string
  - total_count: integer (int64), required. Total number of items matching the query
- has_logs: boolean. Whether any logs exist in the system

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/mcp-logs

Delete MCP tool logs

Deletes MCP tool logs by their IDs.
Requires authenticated management access. Requests admitted without checking
credentials because dashboard authentication is disabled, unconfigured, or
bypassed by an auth whitelist receive 403 before any logs are deleted.

Operation ID: deleteMCPLogs. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/mcp-logs: request body

Required: yes.

Content type: application/json. Schema: object
Delete MCP logs request

- ids: array of string, required. Array of log IDs to delete

### DELETE /api/mcp-logs: responses

Response 200: MCP tool logs deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 400: Bad request. Schema: BifrostError

Response 403: Authentication was bypassed; authenticated management access is required. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp-logs/filterdata

Get available MCP log filter data

Returns the values each MCP log filter can take, read from the MCP tool logs of the last 30 days.

Operation ID: getMCPLogsFilterData. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/mcp-logs/filterdata: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| dimensions | query | no | string | Comma-separated dimensions to return. One or more of tool_names, server_labels, apps, user_agents, virtual_keys, users, teams, customers, business_units, projects. Unrecognised values are ignored, and asking for none returns every dimension. |
| q | query | no | string | Free-text search within the requested dimensions. Passing it bypasses the response cache. |
