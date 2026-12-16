---
title: "MCP: GET /api/mcp/library/filterdata"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/library/filterdata."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-45.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-47.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/library/filterdata.

## GET /api/mcp/library/filterdata

Get MCP library filter data

Returns the distinct categories, connection types, auth types and tags present in
the MCP library, for building filter controls. Returns empty lists when the config
store is disabled.

Operation ID: getMCPLibraryFilterData. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/mcp/library/filterdata: responses

Response 200: Successful response

Content type: application/json. Schema: object
Distinct facet values for filtering the MCP library.

- categories: array of string
- connection_types: array of string
- auth_types: array of string
- tags: array of string

Response 500: Internal server error. Schema: BifrostError

## POST /api/mcp/library/force-sync

Force MCP library sync

Triggers an immediate sync of the MCP server library catalog from the configured
source (framework_config.mcp_library_url, or the default catalog).

Operation ID: forceSyncMCPLibrary. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/mcp/library/force-sync: responses

Response 200: MCP library synced successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## DELETE /api/mcp/library/{id}

Remove an MCP library server

Hides a library entry (remote or custom) by ID. The row is excluded from listings
and the catalog sync does not bring a hidden remote entry back.

Operation ID: deleteMCPLibraryEntry. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/mcp/library/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Numeric library entry ID |

### DELETE /api/mcp/library/{id}: responses

Response 200: MCP library server removed successfully

Content type: application/json. Schema: SuccessResponse
Generic success response

- status: string
- message: string

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## POST /api/mcp/openapi/preview

Preview an OpenAPI spec as MCP tools

Parses an OpenAPI or Swagger document (Swagger 2.0, OpenAPI 3.0, 3.1 and
3.2, JSON or YAML) and returns the MCP tools Bifrost would synthesize from
it, the operations it cannot expose (with the reason), the document's
servers and security schemes, and the resolved upstream base URL. Nothing
is persisted; the UI's "New MCP Server → OpenAPI" flow calls this before
creating the client so the operations can be picked.

Supply the document inline as spec, or as spec_url to have Bifrost
fetch it (the fetched text is echoed back in spec so it can be stored
inline on create). Documents are capped at 5 MiB. When dashboard
authentication is disabled or unconfigured, spec_url must resolve to a
public address and is refused with 403 otherwise.

Operation ID: previewOpenAPISpec. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/mcp/openapi/preview: request body

Required: yes.

Content type: application/json. Schema: MCPOpenAPIPreviewRequest
Parse-only request; one of spec or spec_url is required.

- spec: string. Inline OpenAPI/Swagger document (JSON or YAML text).
- spec_url: string (uri). http(s) URL of the document to fetch. Also resolves relative server URLs when given alongside spec.
- base_url: string (uri). Optional upstream override to preview with.
- include_deprecated: boolean. Default: false
- client_name: string. Name the client will be created with. Tool names are shortened so "<client>-<tool>" fits 64 characters; pass it so the previewed names match the ones create accepts.

## POST /api/mcp/openapi/preview: responses

Response 200: The synthesized tool set and document summary.

Content type: application/json. Schema: MCPOpenAPIPreviewResponse
