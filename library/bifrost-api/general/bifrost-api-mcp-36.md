---
title: "MCP: GET /api/mcp/clients: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/clients: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-35.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-37.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/clients: parameters.

## GET /api/mcp/clients: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Maximum number of clients to return (1–100, default 25). Default: 25 |
| offset | query | no | integer | Number of clients to skip. |
| search | query | no | string | Case-insensitive search by client name. |
| server | query | no | string | Filter to a single client by its exact client_id. |
| connection_type | query | no | string | Comma-separated connection types to include (OR semantics). |
| auth_type | query | no | string | Comma-separated auth types to include (OR semantics). |
| state | query | no | string | Comma-separated runtime connection states to include (OR semantics), resolved against live engine state. Only healthy and unstable are meaningful filter values: healthy matches clients the engine currently reports as healthy; unstable matches everything else (error, pending states, needs_reauth, disabled, not present in the engine). Selecting both, or neither, applies no state filter. Note the response-only needs_reauth projection on per-user clients happens after filtering, so such clients still match healthy. |
| allowed_by_default | query | no | boolean | When true, include clients that are open to all virtual keys (allow_by_default). ORs with virtual_keys. |
| all_virtual_keys | query | no | boolean | Deprecated earlier name of allowed_by_default, still accepted. allowed_by_default decides when both are sent. |
| virtual_keys | query | no | string | Comma-separated virtual key IDs; includes clients explicitly assigned to any of them. ORs with allowed_by_default. |
| code_mode | query | no | boolean | Filter by code-mode clients. Omit for no filter. |
| disabled | query | no | boolean | Filter by disabled status — true returns disabled clients, false returns enabled clients. Omit for no filter. |

## GET /api/mcp/clients: responses

Response 200: Successful response

Content type: application/json. Schema: object
Paginated list of MCP clients.

## GET /api/mcp/clients: responses (cont. 1)

- clients: array of MCPClient, required
  - config: MCPClientConfig. Full MCP client configuration (used in responses)
    - client_id: string. Unique identifier for the MCP client
    - name: string. Display name for the MCP client
    - is_code_mode_client: boolean. Whether this client is available in code mode
    - server_type_on_slug: string. Code mode on this client's own /mcp/<slug> endpoint; "inherit" follows is_code_mode_client. One of: inherit, enabled, disabled
    - connection_type: string. Connection type for MCP client. openapi synthesizes an in-process MCP server from an OpenAPI/Swagger document (see openapi_config): every supported operation becomes a tool whose call is proxied as an HTTP request to the described API.. One of: http, stdio, sse, inprocess, openapi
    - connection_string: string. HTTP or SSE URL (required for HTTP or SSE connections)
    - stdio_config: object. STDIO configuration for MCP client
      - command: string. Executable command to run
      - args: array of string. Command line arguments
      - envs: array of string. Environment variables required
    - openapi_config: MCPOpenAPIConfig. Configuration of an openapi connection-type client. At least one of spec (inline document text, JSON or YAML) or spec_url supplies the document on create. A spec_url alone is fetched once and stored inline, with spec_url kept as provenance. When both are sent, spec is the document and spec_url is the URL its relative servers resolve against (send the preview's spec and spec_url together for this). Supported documents: Swagger 2.0, OpenAPI 3.0, 3.1 and 3.2. spec_size, spec_hash, spec_title, openapi_version and operation_count are computed by Bifrost and informational on read; spec itself is omitted from client reads (use GET /api/mcp/client/{id}/openapi-spec).
      - spec: string. Inline OpenAPI/Swagger document (JSON or YAML text). Write-only.
