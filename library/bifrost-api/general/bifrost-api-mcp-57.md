---
title: "MCP: POST /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-56.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-58.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}.

## POST /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}

Assign Virtual MCP to a virtual key

Operation ID: attachVirtualMCPVirtualKey. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer (uint) |  |
| vkId | path | yes | string |  |

### POST /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}: responses

Response 200: Virtual key assigned

Content type: application/json. Schema: object

- success: boolean

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 409: The virtual key is managed by an access profile; assign the Virtual MCP through that access profile instead.. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}

Unassign Virtual MCP from a virtual key

Operation ID: detachVirtualMCPVirtualKey. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer (uint) |  |
| vkId | path | yes | string |  |

### DELETE /api/mcp/virtual-mcps/{id}/virtual-keys/{vkId}: responses

Response 200: Virtual key unassigned

Content type: application/json. Schema: object

- success: boolean

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /v1/mcp/tool/execute

Execute MCP tool

Executes an MCP tool and returns the result.

Operation ID: executeMCPTool. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/mcp/tool/execute: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| format | query | no | string | Format of the tool execution request/response. One of: chat, responses Default: "chat" |

## POST /v1/mcp/tool/execute: request body

Required: yes.

Content type: application/json. Schema: ExecuteToolRequest
MCP tool execution request. The schema depends on the format query parameter: - format=chat or empty (default): Use ChatAssistantMessageToolCall schema - format=responses: Use ResponsesToolMessage schema

- variant 1: object. Chat format - uses ChatAssistantMessageToolCall schema
  - index: integer
  - type: string
  - id: string
  - function: object, required
    - name: string
    - arguments: string
- variant 2: object. Responses format - uses ResponsesToolMessage schema
  - call_id: string. Common call ID for tool calls and outputs
  - name: string, required. Tool function name (required for execution)
  - arguments: string. Tool function arguments as JSON string
  - output: object. Tool execution output
  - action: object. Tool action configuration
  - error: string. Error message if tool execution failed

Example:

```json
{
  "id": "call_123",
  "type": "function",
  "function": {
    "name": "get_weather",
    "arguments": "{\"location\": \"San Francisco\"}"
  }
}
```

## POST /v1/mcp/tool/execute: responses

Response 200: Tool executed successfully

Content type: application/json. Schema: one of: ChatMessage, object
MCP tool execution response.
