---
title: "MCP: POST /api/mcp/openapi/preview: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/openapi/preview: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-46.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-48.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/openapi/preview: responses (cont. 1).

## POST /api/mcp/openapi/preview: responses (cont. 1)

- title: string
- version: string. info.version of the document.
- openapi_version: string. Detected document version.
- description: string
- servers: array of string
- base_url: string. Resolved upstream base URL (override, else the first absolute server). Empty when none could be resolved, with a warning, or when operation_servers is true.
- operation_servers: boolean. True when the document has no usable top-level server but every operation declares its own absolute server; no base URL is needed and each call goes to its operation's server.
- security_schemes: array of object
  - name: string
  - type: string. One of: apiKey, http, oauth2, openIdConnect, mutualTLS
  - in: string. apiKey schemes only.. One of: header, query, cookie
  - param_name: string. apiKey schemes only — the header, query or cookie name.
  - scheme: string. http schemes only — bearer or basic.
  - description: string
  - supported: boolean. Whether a credential for this scheme can be configured (apiKey header/query/cookie, http bearer/basic).
  - reason: string. Why the scheme is unsupported.
- tools: array of object
  - name: string. Synthesized tool name (sanitized operationId, or method_path).
  - operation_id: string
  - method: string
  - path: string
  - summary: string
  - description: string
  - deprecated: boolean
  - input_schema: object. JSON Schema of the tool's arguments (parameters and request body flattened).
  - annotations: object. MCP tool annotations derived from the HTTP method (readOnlyHint, destructiveHint, idempotentHint, openWorldHint).
  - warnings: array of string
- unsupported: array of object
  - operation_id: string
  - method: string
  - path: string
  - reason: string
- warnings: array of string
- tool_count: integer
- spec_size: integer
- spec_hash: string
- spec: string. The fetched document text, present only when the request named a spec_url.

## POST /api/mcp/openapi/preview: responses (cont. 2)

- spec_url: string. The URL the document was finally read from after redirects, present only when the request named a spec_url. Relative servers resolve against it, so send it with the fetched text on create.

Response 400: Neither spec nor spec_url was given, or the document does not parse as a supported OpenAPI/Swagger version, or declares no operations.

Response 403: The request was not genuinely authenticated and spec_url resolves to a loopback, private-network, link-local or CGNAT address (or cannot be resolved).

Response 413: The document exceeds 5 MiB.

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/mcp/per-user-headers/credential/{id}

Revoke a per-user-headers credential (deprecated path)

Hard-deletes a per-user-headers credential row by primary key, plus any
pending header submission flow for the same binding. Callers may delete
their own credentials; deleting another identity's also needs
MCPGateway:Delete. A credential outside the caller's visibility is not
found.

Deprecated. Use DELETE /api/mcp/sessions/{id}, which revokes a header
credential the same way, along with every other row kind the sessions
list shows.

Operation ID: revokePerUserHeadersCredential. Auth: ManagementBearerAuth or BasicAuth. Deprecated.

### DELETE /api/mcp/per-user-headers/credential/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Credential row primary key |

### DELETE /api/mcp/per-user-headers/credential/{id}: responses

Response 204: Revoked

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: The credential is someone else's and the caller may not revoke others' credentials

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
