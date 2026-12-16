---
title: "MCP: PUT /api/mcp/client/{id}: request body (cont. 11)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/client/{id}: request body (cont. 11)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-25.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-27.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/client/{id}: request body (cont. 11).

## PUT /api/mcp/client/{id}: request body (cont. 11)

  - role_arn: one of: string, object. IAM role to assume before signing. Omitted: requests are signed with Bifrost's own identity from the default credential chain (environment, EKS Pod Identity, IRSA, instance profile). Supports env.VAR_NAME and vault.path references.
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - external_id: one of: string, object. External ID for the AssumeRole call, when the role's trust policy requires one. Requires role_arn. Supports env.VAR_NAME and vault.path references. Always masked in API responses, also when entered as a literal. On update, sending the mask back keeps the stored value, also when role_arn changes; send the new external ID when the new role needs a different one. On create, send the value itself or a reference.
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - session_name: one of: string, object. Role session name, 2 to 64 of letters, digits and +=,.@_-. Empty: bifrost-session. Requires role_arn. Supports env.VAR_NAME and vault.path references.
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses

## PUT /api/mcp/client/{id}: request body (cont. 12)

      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
- disabled: boolean. When true, the client's connection, health monitor, and tool syncer are shut down. The client entry is preserved so it can be re-enabled later by sending disabled: false. Disabled clients do not expose tools to inference requests.. Default: false
- tls_config: object. TLS configuration for HTTP, SSE and OpenAPI connections (for OpenAPI, the HTTP client that calls the API). Not applicable to stdio or inprocess connection types. On an enabled client a change applies at once: a client with a persistent connection reconnects with it, a per-call client uses it from its next call, and an OpenAPI client rebuilds the HTTP client that calls the API. A per-call client with none, headers or oauth auth also refreshes its tool list with it; a per-user client's tool list picks it up at its next periodic check. For headers and none auth the change is first tried against the server, and a failure answers 422 with nothing changed. If applying it to the live client then fails, the change is still stored and the answer is 200 with status partial_success. A client with a persistent connection then keeps serving on its current connection and uses the stored change from its next reconnect; call POST /api/mcp/client/{id}/reconnect to apply it now. The exception is a redial that finds the client's OAuth credential needs re-authorization: the connection is closed and the client moves to needs_reauth until it is reauthorized. A disabled client stores the change and connects with it when it is enabled again.
  - insecure_skip_verify: boolean. Disable TLS certificate verification. Takes priority over ca_cert_pem when both are set. Use only in development or trusted isolated environments. Not recommended for production.
