---
title: "MCP: GET /api/mcp/clients: responses (cont. 13)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/clients: responses (cont. 13)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-42.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-44.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/clients: responses (cont. 13).

## GET /api/mcp/clients: responses (cont. 13)

  - credential: object. Read-only view of the credential the client holds on its own behalf, as opposed to the per-caller credentials listed under /api/mcp/sessions: the shared token of an oauth client, the retained admin token of a per_user_oauth or token_exchange client, or the retained admin header values of a per_user_headers client. Absent for auth types that hold no such credential (none, headers), while none has been issued yet (a client still pending its one-time authorization), and for a client with per_user_discovery on, which keeps none. Secret material never appears: a refresh token is reported as present or absent, and header values only by name.
    - kind: string, required. One of: oauth, headers
    - status: string, required. oauth credentials are active, orphaned or needs_reauth; headers credentials are active, orphaned or needs_update.. One of: active, orphaned, needs_reauth, needs_update
    - status_reason: string. Why an oauth credential left active: the provider's rejection of the last refresh (HTTP status plus the OAuth error and description), a credential rotation, or a failed admin exchange. Absent while active and for headers credentials.
    - expires_at: string (date-time). When the access token of an oauth credential expires. Absent when the provider did not report an expiry, and for headers credentials.
    - last_refreshed_at: string (date-time). Set on an oauth credential once its access token has been refreshed or the credential re-authorized at least once.
    - has_refresh_token: boolean, required. Whether the provider issued a refresh token, so the access token can be renewed without another consent. Always false for headers credentials.
    - scopes: array of string. The scopes the provider reported at consent time. Absent when it reported none.

## GET /api/mcp/clients: responses (cont. 14)

    - header_keys: array of string. The names of the headers the stored admin values of a headers credential cover, sorted. Absent when the stored values hold no headers or could not be read. A name in the client's per_user_header_keys that is missing from a present list is one the stored values predate.
    - created_at: string (date-time), required
    - updated_at: string (date-time), required
- count: integer, required. Number of clients returned in this page
- total_count: integer (int64), required. Total number of clients matching the query (before pagination)
- limit: integer, required. Page size used for the response
- offset: integer, required. Page offset used for the response

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp/library

List MCP library servers

Returns a paginated, searchable, filterable list of the MCP server library catalog,
with whether an MCP client already installs each entry. Multi-value filters accept a
comma-separated list and use OR semantics within a field. Returns an empty page when
the config store is disabled.

Operation ID: listMCPLibrary. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/mcp/library: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Maximum number of entries to return (default 25, values above 100 are clamped to 100). Default: 25 |
| offset | query | no | integer | Number of entries to skip. |
| search | query | no | string | Case-insensitive search over name, description and publisher. |
| category | query | no | string | Comma-separated categories to include (OR semantics). |
| connection_type | query | no | string | Comma-separated connection types to include (http, stdio, sse). |
| auth_type | query | no | string | Comma-separated auth types to include (OR semantics). |
| tags | query | no | string | Comma-separated tags; includes entries carrying any of them. |
| sort_by | query | no | string | Sort column. Unknown values sort by name. One of: name, category, publisher, created_at, updated_at Default: "name" |
| order | query | no | string | Sort direction. One of: asc, desc Default: "asc" |
