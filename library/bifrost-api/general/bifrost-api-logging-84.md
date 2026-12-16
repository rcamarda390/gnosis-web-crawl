---
title: "Logging: GET /api/mcp-logs/filterdata: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/mcp-logs/filterdata: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-83.md
  - by-subject/bifrost-api/general/bifrost-api-logging-85.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/mcp-logs/filterdata: responses.

## GET /api/mcp-logs/filterdata: responses

Response 200: Successful response

Content type: application/json. Schema: object
Available MCP log filter data

- tool_names: array of string. All unique tool names
- server_labels: array of string. All unique server labels
- apps: array of string. Client apps detected from the callers' User-Agent, for the apps dimension.
- user_agents: array of string. Raw caller User-Agent strings, for the user_agents dimension.
- virtual_keys: array of object. All unique virtual keys
  - id: string. Virtual key ID
  - name: string. Virtual key name
  - value: string. Virtual key value (redacted if applicable)
- users: array of object. Users that appear in the MCP logs, for the users dimension. A user with no recorded name is listed with an empty name.
  - id: string
  - name: string
- teams: array of object. Teams that appear in the MCP logs, for the teams dimension, including every team of a call recorded under several.
  - id: string
  - name: string
- customers: array of object. Customers that appear in the MCP logs, for the customers dimension, including every customer of a call recorded under several.
  - id: string
  - name: string
- business_units: array of object. Business units that appear in the MCP logs, for the business_units dimension, including every business unit of a call recorded under several.
  - id: string
  - name: string
- projects: array of object. Projects that appear in the MCP logs, for the projects dimension.
  - id: string
  - name: string

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp-logs/histogram

Get MCP tool call volume histogram

Returns time-bucketed volume of finished MCP tool calls with a success, error and cancelled breakdown.

Operation ID: getMCPLogsHistogram. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/mcp-logs/histogram: parameters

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
