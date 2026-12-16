---
title: "MCP: POST /api/mcp/library: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/library: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-44.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-46.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/library: request body.

## POST /api/mcp/library: request body

Required: yes.

Content type: application/json. Schema: object
A custom MCP server to publish into the library. The slug is generated from name; a name whose slug already exists is rejected with 409.

- name: string, required. Must contain at least one alphanumeric character
- description: string
- category: string
- connection_type: string, required. One of: http, stdio, sse
- connection_url: string. Required for http and sse entries
- stdio_config: object. Required (with a non-empty command) for stdio entries
  - command: string. Executable command to run
  - args: array of string. Command line arguments
  - envs: array of string. Environment variables required
- auth_type: string. Defaults to none. One of: none, headers, oauth, per_user_oauth, per_user_headers, token_exchange, client_credentials, aws_sigv4
- required_header_keys: array of string
- icon_url: string
- docs_url: string
- publisher: string
- tags: array of string

## POST /api/mcp/library: responses

Response 200: MCP library server published successfully

Content type: application/json. Schema: object

- status: string
- message: string
- entry: object. An MCP server in the library catalog, synced from the remote source or published by the organization.
  - id: integer
  - slug: string. URL-safe identifier generated from the name
  - name: string
  - description: string
  - category: string
  - connection_type: string. Connection type for MCP client. openapi synthesizes an in-process MCP server from an OpenAPI/Swagger document (see openapi_config): every supported operation becomes a tool whose call is proxied as an HTTP request to the described API.. One of: http, stdio, sse, inprocess, openapi
  - connection_url: string. Server URL for http and sse entries
  - stdio_config: object. STDIO configuration for MCP client
    - command: string. Executable command to run
    - args: array of string. Command line arguments
    - envs: array of string. Environment variables required

## POST /api/mcp/library: responses (cont. 1)

  - auth_type: string. Authentication type for MCP connections: - none: No authentication - headers: Static header-based authentication (admin sets API keys / custom headers once, shared by all callers) - oauth: OAuth 2.0 authentication (server-level, admin authenticates once) - per_user_oauth: Per-user OAuth 2.0 authentication (each user authenticates individually) - per_user_headers: Per-user headers (each user submits their own header values; admin declares the schema) - token_exchange: Delegated token exchange (each caller's own identity-provider token is exchanged for a short-lived token scoped to this server on every call; nothing is stored per caller). Requires an enabled identity-provider integration (enterprise). - client_credentials: OAuth client_credentials grant with a client registered in advance at the server's authorization server; one token is shared by every caller and no user signs in (MCP OAuth Client Credentials extension). - aws_sigv4: AWS Signature Version 4. Bifrost signs every request with its own AWS identity, optionally assuming a role first, for servers that require AWS IAM such as Amazon Bedrock AgentCore Gateway. For connection_type "openapi", the upstream API's requests are signed.. One of: none, headers, oauth, per_user_oauth, per_user_headers, token_exchange, client_credentials, aws_sigv4
  - required_header_keys: array of string
  - icon_url: string
  - docs_url: string
  - publisher: string
  - tags: array of string
  - metadata: object
  - source: string. remote rows come from the catalog sync; custom rows were published through POST /api/mcp/library and are never overwritten by the sync.. One of: remote, custom
  - created_at: string (date-time)
  - updated_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 409: An MCP library server with this name already exists. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/mcp/library: responses (cont. 2)

Response 503: Config store not available. Schema: BifrostError
