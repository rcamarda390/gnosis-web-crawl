---
title: "MCP: PUT /api/mcp/client/{id}: request body (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/client/{id}: request body (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-23.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-25.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/client/{id}: request body (cont. 7).

## PUT /api/mcp/client/{id}: request body (cont. 7)

  - authorization_server_url: string. Overrides the Authorization Server the exchange request is sent to. Only needed when the audience is registered on a different Authorization Server than the one used for SSO login (e.g. Okta's per-resource Custom Authorization Servers). Leave unset to use the deployment's SSO login issuer, which is correct for providers with a single tenant-wide token endpoint (Entra, Auth0).
- client_credentials: any and one of: object, object and any and any. For client_credentials clients only. Omitted preserves the stored configuration; when sent, it replaces the stored block, and when it differs from it, Bifrost discovers what was left empty and requests one token. Round-tripped from a prior GET: - a masked client_id keeps the stored value; - a masked plain-text client_secret or private_key keeps the stored value, except when token_url or assertion_audience changes, which requires the secret or key itself (400 otherwise); - an env. or vault. reference is kept as the reference, also when the target changes, since the credential is never sent back. Sending an env. or vault. reference requires an authenticated admin (403 when dashboard authentication is off); to change other settings, omit client_credentials and the stored block is kept. If the token request succeeds but reconnecting the live client fails, the change is saved and the response is 200 with status partial_success; the client retries with the new credentials, so do not resend them.

## PUT /api/mcp/client/{id}: request body (cont. 8)

  - token_url: string. Token endpoint (https; http only on a loopback host). When empty on create or update, it is discovered from the MCP server's OAuth metadata and stored, and the authorization server must advertise the client_credentials grant. Changing it, or clearing it to discover again, requires a masked plain-text client_secret or private_key to be resent; an env. or vault. reference is kept. A token endpoint on a private network must be on the OAuth Private Network Allowlist in MCP Settings (mcp_oauth_private_allowlist); otherwise the save fails.
  - client_id: one of: string, object and one of: string, object, object, required. Bifrost's client ID at the authorization server. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
  - client_secret: one of: string, object. Client secret. Exactly one of client_secret and private_key is required. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - auth_method: string. How client_secret is sent. Empty: HTTP Basic unless the discovered metadata lists only client_secret_post; the stored value is the one chosen. Requires client_secret.. One of: , client_secret_basic, client_secret_post
  - private_key: one of: string, object. PEM RSA or EC private key. Bifrost authenticates with private_key_jwt, a client assertion signed with this key, instead of a secret. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
