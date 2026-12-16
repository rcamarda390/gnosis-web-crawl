---
title: "MCP: POST /api/mcp/client: request body (cont. 23)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 23)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-12.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-14.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 23).

## POST /api/mcp/client: request body (cont. 23)

  - client_credentials: any and one of: object, object and any and any. Required when creating a client with auth_type "client_credentials". Not accepted for connection_type "stdio" or "openapi".
    - token_url: string. Token endpoint (https; http only on a loopback host). When empty on create or update, it is discovered from the MCP server's OAuth metadata and stored, and the authorization server must advertise the client_credentials grant. Changing it, or clearing it to discover again, requires a masked plain-text client_secret or private_key to be resent; an env. or vault. reference is kept. A token endpoint on a private network must be on the OAuth Private Network Allowlist in MCP Settings (mcp_oauth_private_allowlist); otherwise the save fails.
    - client_id: one of: string, object and one of: string, object, object, required. Bifrost's client ID at the authorization server. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
    - client_secret: one of: string, object. Client secret. Exactly one of client_secret and private_key is required. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - auth_method: string. How client_secret is sent. Empty: HTTP Basic unless the discovered metadata lists only client_secret_post; the stored value is the one chosen. Requires client_secret.. One of: , client_secret_basic, client_secret_post
    - private_key: one of: string, object. PEM RSA or EC private key. Bifrost authenticates with private_key_jwt, a client assertion signed with this key, instead of a secret. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses

## POST /api/mcp/client: request body (cont. 24)

    - key_id: string. kid header of the client assertion. Requires private_key.
    - signing_algorithm: string. Client assertion signing algorithm. Empty: chosen from the key on save, the ES algorithm for an EC key's curve, or for an RSA key the first RSA algorithm the authorization server advertises, else RS256; the stored value is the one chosen. With an env. or vault. private_key the key is not read on save, so empty means RS256: set it (for example ES256 for an EC key) when the authorization server does not accept RS256. Requires private_key.. One of: , RS256, RS384, RS512, PS256, PS384, PS512, ES256, ES384, ES512
    - assertion_audience: string. aud of the client assertion (https; http only on a loopback host). Empty: the token endpoint. Changing it requires a masked plain-text private_key to be resent; an env. or vault. reference is kept. Requires private_key.
    - scopes: array of string. Scopes to request, sent space-joined.
    - resource: string. Resource indicator (RFC 8707) sent on the token request. Omitted: the MCP server URL. Empty string: not sent.
    - audience: string. audience parameter sent on the token request, for authorization servers that choose the API from it rather than from resource, such as Auth0 (the API Identifier). Empty: not sent.
  - aws_sigv4: any. Required when creating a client with auth_type "aws_sigv4". Not accepted for connection_type "stdio". headers and allowed_extra_headers cannot name Authorization or any X-Amz-* header, which the signer sets (400).
    - region: one of: string, object, required. AWS region requests are signed for, such as us-east-1 or us-gov-west-1. Supports env.VAR_NAME and vault.path references. A value from a reference is redacted in API responses; a literal is returned as set.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
