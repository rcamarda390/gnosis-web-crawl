---
title: "MCP: GET /api/mcp/clients: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/clients: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-39.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-41.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/clients: responses (cont. 8).

## GET /api/mcp/clients: responses (cont. 8)

    - max_protocol_version: string. Newest MCP protocol version Bifrost offers this server. "" follows the global mcp_max_protocol_version client config; "auto" uses the newest version Bifrost supports.. One of: , auto, 2026-07-28, 2025-11-25, 2025-06-18
  - tools: array of object
    - name: string
    - description: string
    - parameters: object
    - strict: boolean
    - title: string. Display name the server gives the tool.
    - icons: array of object. Icons the server gives the tool.
      - src: string, required
      - mimeType: string
      - sizes: array of string
      - theme: string. One of: light, dark
    - output_schema: object. JSON Schema of the structured result the tool returns, when the server declares one.
    - annotations: object. Behavior hints the server gives the tool.
      - title: string
      - readOnlyHint: boolean
      - destructiveHint: boolean
      - idempotentHint: boolean
      - openWorldHint: boolean
  - resources: array of object. Resources the server lists, as last discovered; empty when it offers none. URIs are the server's own.
    - uri: string, required
    - name: string, required
    - title: string
    - description: string
    - mimeType: string
    - size: integer (int64). Size in bytes, when the server reports it
    - annotations: object
      - audience: array of string
      - priority: number
      - lastModified: string (date-time)
    - icons: array of MCPIcon
      - src: string, required. HTTP(S) or data URI
      - mimeType: string
      - sizes: array of string. Sizes such as "48x48", or "any"
      - theme: string. One of: light, dark
    - _meta: object
  - resource_templates: array of object. Resource templates the server lists, as last discovered; empty when it offers none.
    - uriTemplate: string, required. RFC 6570 URI template
    - name: string, required
    - title: string
    - description: string
    - mimeType: string
    - annotations: object
      - audience: array of string

## GET /api/mcp/clients: responses (cont. 9)

      - priority: number
      - lastModified: string (date-time)
    - icons: array of MCPIcon
      - (fields of MCPIcon listed above)
    - _meta: object
  - prompts: array of object. Prompts the server lists, as last discovered; empty when it offers none. Names are prefixed with the client name, like tools.
    - name: string, required
    - title: string
    - description: string
    - arguments: array of object
      - name: string, required
      - title: string
      - description: string
      - required: boolean
    - icons: array of MCPIcon
      - (fields of MCPIcon listed above)
    - _meta: object
  - callers_by_tool: object, map of string to integer. Set for a client with per_user_discovery on, whose tools are the names seen in its callers' discoveries, names only, since descriptions and schemas can differ from one caller to another: how many callers' discoveries include each. Absent until a caller holds one.
