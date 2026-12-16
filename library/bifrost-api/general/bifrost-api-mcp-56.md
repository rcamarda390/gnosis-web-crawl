---
title: "MCP: PUT /api/mcp/virtual-mcps/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/virtual-mcps/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-55.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-57.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/virtual-mcps/{id}.

## PUT /api/mcp/virtual-mcps/{id}

Update Virtual MCP

Partial update: an omitted field keeps its current value, and
endpoint_slug is ignored because it is immutable after create.

To clear instructions, send an empty string; null reads as "not
provided" and leaves the stored text in place.

Operation ID: updateVirtualMCP. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/mcp/virtual-mcps/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer (uint) |  |

## PUT /api/mcp/virtual-mcps/{id}: request body

Required: yes.

Content type: application/json. Schema: object
Partial update: every field is optional and an omitted one preserves its current value. endpoint_slug is ignored because it is immutable after create. To clear instructions, send an empty string; null reads as "not provided" and leaves the stored text in place.

- name: string
- endpoint_slug: string. Honored on create only.
- description: string, nullable
- instructions: string, nullable. Model-facing guidance. See VirtualMCP.instructions.
- instructions_mode: string. One of: append, replace. Default: "append"
- enabled: boolean
- tools: array of object
  - mcp_client_id: string, required. ID of a deployed MCP client (its client_id, not its name). A value that names no client is rejected with 400.
  - tool_names: array of string. Specific tools from this client to include in the group. An empty or omitted array means "all tools from this client".

## PUT /api/mcp/virtual-mcps/{id}: responses

Response 200: Virtual MCP updated

Content type: application/json. Schema: object

- virtual_mcp: object
  - id: integer (uint)
  - name: string
  - endpoint_slug: string. Slug this Virtual MCP is served under at /mcp/{endpoint_slug}. Set on create and immutable afterwards.
  - description: string, nullable. Operator-facing note. Never sent to a model.
  - instructions: string, nullable. Model-facing guidance served with this Virtual MCP's tools, wrapped in a <virtual_mcp name="..."> block on the /mcp/{endpoint_slug} initialize response. Unlike description, this reaches the model. Only forwarded when the deployment's mcp_server_instructions_mode is gateway or all; at off it is stored but never sent.
  - instructions_mode: string. How instructions combines with what the source MCP servers advertise. append keeps the inherited text and adds this Virtual MCP's own after it. replace drops the inherited text from every source server, sending only instructions.. One of: append, replace. Default: "append"
  - enabled: boolean
  - tools: array of object
    - mcp_client_id: string, required. ID of a deployed MCP client (its client_id, not its name). A value that names no client is rejected with 400.
    - tool_names: array of string. Specific tools from this client to include in the group. An empty or omitted array means "all tools from this client".
  - virtual_key_ids: array of string. Virtual keys this Virtual MCP is assigned to. Change it with the attach and detach endpoints.
  - created_at: string (date-time)
  - updated_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 409: Conflict with the current state of the resource. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/mcp/virtual-mcps/{id}

Delete Virtual MCP

Operation ID: deleteVirtualMCP. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/mcp/virtual-mcps/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer (uint) |  |

### DELETE /api/mcp/virtual-mcps/{id}: responses

Response 200: Virtual MCP deleted

Content type: application/json. Schema: object

- success: boolean

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
