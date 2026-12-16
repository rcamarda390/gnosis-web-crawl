---
title: "MCP: POST /api/mcp/sessions/{id}/refresh"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/sessions/{id}/refresh."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-52.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-54.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/sessions/{id}/refresh.

## POST /api/mcp/sessions/{id}/refresh

Refresh the tools of an MCP session's caller

Discovers the tools, prompts and resources of the caller a session row
belongs to again, with the credential the row stores, and keeps what it
finds as that caller's discovery of the row's MCP client. Use it after the
upstream server adds or removes tools, so the caller is served them
without signing in again.

Only an active OAuth token or header credential of a user or vk
caller can be refreshed, on an MCP client with per_user_discovery on
that is not awaiting admin verification. A user row can be refreshed
only by that user, and a vk row only by a caller who may act on others'
credentials; the row's can_refresh says whether the caller may.

A refresh that cannot discover answers 502 and keeps the caller's
existing discovery. If the row is revoked or replaced while discovery
runs, nothing is stored and the refresh answers 409.

Operation ID: refreshMcpSession. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/sessions/{id}/refresh: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Session row ID (OAuth token or header credential) |

## POST /api/mcp/sessions/{id}/refresh: responses

Response 200: The caller's tools were discovered again

Content type: application/json. Schema: object
Response for POST /api/mcp/sessions/{id}/refresh, with what the new discovery holds.

- status: string, required
- tool_count: integer, required. Tools the caller's new discovery holds
- prompt_count: integer, required. Prompts the caller's new discovery holds
- resource_count: integer, required. Resources plus resource templates the caller's new discovery holds

Response 400: The row cannot be refreshed: its client keeps one tool list for every caller, it belongs to a session-bound caller, its client is awaiting admin verification, or its credential needs reauthorizing or updated headers first

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: A user's session, refreshed by someone other than that user, or a virtual key's session, refreshed by a caller who may not act on others' credentials

Response 404: Resource not found. Schema: BifrostError

Response 409: The row was revoked or replaced while its tools were being discovered

Response 500: Internal server error. Schema: BifrostError

Response 502: Discovery with the stored credential failed; the caller keeps their existing discovery

Response 503: The config store is disabled. Schema: BifrostError

## GET /api/mcp/virtual-mcps

List Virtual MCPs

Returns Virtual MCPs with their virtual key assignments. limit defaults
to 25 and is capped at 100.

Operation ID: listVirtualMCPs. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/mcp/virtual-mcps: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. Default: 25 |
| offset | query | no | integer | Default: 0 |
| search | query | no | string | Search by name. |
| mcp_client_id | query | no | string | Only Virtual MCPs with a tool spec for this MCP client (exact client_id match). total_count counts only the matches, so this answers which Virtual MCPs bundle a server without paging through every Virtual MCP. |
