---
title: "MCP: POST /api/mcp/client: request body (cont. 35)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 35)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-18.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-20.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 35).

## POST /api/mcp/client: request body (cont. 35)

  - user_headers: object, map of string to string. Used only at create time when auth_type is per_user_headers. A sample set of header values the admin supplies so Bifrost can run a one-time upstream verify and discover the tool list. The create call also keeps them as the client's admin discovery credential, as POST /api/mcp/client/{id}/verify-headers does, used only for periodic and on-demand (POST /api/mcp/client/{id}/refresh-tools) tool-list refresh. Keeping them is best effort: if storing the credential fails, the client is still created. Each end-user submits their own values at runtime.
  - openapi_config: MCPOpenAPIConfig, required. Configuration of an openapi connection-type client. At least one of spec (inline document text, JSON or YAML) or spec_url supplies the document on create. A spec_url alone is fetched once and stored inline, with spec_url kept as provenance. When both are sent, spec is the document and spec_url is the URL its relative servers resolve against (send the preview's spec and spec_url together for this). Supported documents: Swagger 2.0, OpenAPI 3.0, 3.1 and 3.2. spec_size, spec_hash, spec_title, openapi_version and operation_count are computed by Bifrost and informational on read; spec itself is omitted from client reads (use GET /api/mcp/client/{id}/openapi-spec).
    - spec: string. Inline OpenAPI/Swagger document (JSON or YAML text). Write-only.
    - spec_url: string (uri). http(s) URL of the document. Fetched on create when spec is empty; sent with spec, it is the URL relative servers resolve against.
    - base_url: string (uri). Upstream API base URL. Defaults to the document's first server; required when the document declares none or only relative ones.
    - security_credentials: object, map of string to object. Credentials keyed by the document's securitySchemes name.
      - value: string
      - username: string
      - password: string

## POST /api/mcp/client: request body (cont. 36)

    - include_deprecated: boolean. Expose operations the document marks deprecated.. Default: false
    - max_response_bytes: integer. Cap on the upstream response body returned to the model (0 = default 64 KiB).
    - spec_size: integer
    - spec_hash: string. SHA-256 of the stored document.
    - spec_title: string
    - openapi_version: string. Detected document version, e.g. "2.0", "3.0.3", "3.1.0", "3.2.0".
    - operation_count: integer. Number of tools synthesized from the document.

## POST /api/mcp/client: responses

Response 200: MCP client added successfully. For auth_type "oauth" and "per_user_oauth" the client is not created yet — the response is the pending_oauth variant carrying authorize_url plus status_url / complete_url / next_steps hints; the client is created when the flow is completed via complete_url.

Content type: application/json. Schema: one of: SuccessResponse, OAuthFlowInitiation
