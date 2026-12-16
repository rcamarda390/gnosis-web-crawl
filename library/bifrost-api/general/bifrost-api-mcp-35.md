---
title: "MCP: POST /api/mcp/client/{id}/verify-headers"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client/{id}/verify-headers."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-34.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-36.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client/{id}/verify-headers.

## POST /api/mcp/client/{id}/verify-headers

Verify a pending per-user-headers MCP client

Completes the admin verification for an MCP client with auth_type
"per_user_headers". The admin supplies sample values for every declared
per_user_header_keys entry; Bifrost opens an upstream connection with
them, discovers the tool list, persists it, and transitions the client
to connected. The sample values are retained as the admin discovery
credential the periodic tool syncer uses to refresh the tool list; each
end-user still submits their own values at runtime. Synchronous; no
browser flow.

Serves two situations: the one-time bootstrap verification for a client
sitting in pending_verification (declared via config.json), and a
voluntary refresh of an already-verified client's retained admin
discovery credential — resubmitting sample values always re-runs
verification and upserts the credential back to active, whether or not
it currently needs repair (mirrors POST /reauthorize for OAuth-based
clients).

A client with per_user_discovery on is verified the same way, but
keeps neither the sample values nor the tools they discover: each
caller's tools are discovered with their own values. Once it is
verified it has no admin credential to refresh, and a repeat call gets
400.

Operation ID: verifyMCPClientHeaders. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/client/{id}/verify-headers: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | MCP client ID |

## POST /api/mcp/client/{id}/verify-headers: request body

Required: yes.

Content type: application/json. Schema: object

- user_headers: object, map of string to string, required. Sample value for every header name declared in the client's per_user_header_keys. Used for the verification connection, then retained as the admin discovery credential for periodic tool-list refresh. Never used for end-user traffic and never surfaced on /api/mcp/sessions.

## POST /api/mcp/client/{id}/verify-headers: responses

Response 200: Client verified; tools discovered and client connected

Content type: application/json. Schema: object

- status: string. One of: success
- message: string
- tools_count: integer. Number of tools discovered during verification. A client with per_user_discovery on does not keep them.

Response 400: Client is not auth_type "per_user_headers", has no per_user_header_keys declared, user_headers is missing required keys, or the client has per_user_discovery on and is already verified. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 422: Upstream verification failed with the supplied header values. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp/clients

List MCP clients

Returns a paginated list of configured MCP clients with their tools and connection state.
Supports case-insensitive name search and exact-match filtering by connection type, auth type,
code-mode, and enabled/disabled status. Multi-value filters accept a comma-separated list and
use OR semantics within a field.

Operation ID: getMCPClients. Auth: ManagementBearerAuth or BasicAuth.
