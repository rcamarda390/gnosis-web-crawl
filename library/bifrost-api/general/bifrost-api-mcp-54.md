---
title: "MCP: GET /api/mcp/virtual-mcps: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/virtual-mcps: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-53.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-55.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/virtual-mcps: responses.

## GET /api/mcp/virtual-mcps: responses

Response 200: Successful response

Content type: application/json. Schema: object

- virtual_mcps: array of object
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
- count: integer. Number of Virtual MCPs in this page.
- total_count: integer. Total matching the query across all pages.
- limit: integer
- offset: integer

Response 500: Internal server error. Schema: BifrostError

## POST /api/mcp/virtual-mcps

Create Virtual MCP

Creates a Virtual MCP and serves it at /mcp/{endpoint_slug}.

Set instructions to give the model guidance alongside this Virtual MCP's
tools, and instructions_mode to choose whether the source servers' own
instructions are kept (append) or dropped (replace).

Operation ID: createVirtualMCP. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/virtual-mcps: request body

Required: yes.

Content type: application/json. Schema: object
name is required. Omitting tools (or sending []) creates a Virtual MCP that exposes no tools. enabled defaults to true and instructions_mode to append.

- name: string, required
- endpoint_slug: string. Honored on create only.
- description: string, nullable
- instructions: string, nullable. Model-facing guidance. See VirtualMCP.instructions.
- instructions_mode: string. One of: append, replace. Default: "append"
- enabled: boolean
- tools: array of object
  - mcp_client_id: string, required. ID of a deployed MCP client (its client_id, not its name). A value that names no client is rejected with 400.
  - tool_names: array of string. Specific tools from this client to include in the group. An empty or omitted array means "all tools from this client".
