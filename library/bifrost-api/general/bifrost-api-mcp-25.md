---
title: "MCP: PUT /api/mcp/client/{id}: request body (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/client/{id}: request body (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-24.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-26.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/client/{id}: request body (cont. 9).

## PUT /api/mcp/client/{id}: request body (cont. 9)

    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - key_id: string. kid header of the client assertion. Requires private_key.
  - signing_algorithm: string. Client assertion signing algorithm. Empty: chosen from the key on save, the ES algorithm for an EC key's curve, or for an RSA key the first RSA algorithm the authorization server advertises, else RS256; the stored value is the one chosen. With an env. or vault. private_key the key is not read on save, so empty means RS256: set it (for example ES256 for an EC key) when the authorization server does not accept RS256. Requires private_key.. One of: , RS256, RS384, RS512, PS256, PS384, PS512, ES256, ES384, ES512
  - assertion_audience: string. aud of the client assertion (https; http only on a loopback host). Empty: the token endpoint. Changing it requires a masked plain-text private_key to be resent; an env. or vault. reference is kept. Requires private_key.
  - scopes: array of string. Scopes to request, sent space-joined.
  - resource: string. Resource indicator (RFC 8707) sent on the token request. Omitted: the MCP server URL. Empty string: not sent.
  - audience: string. audience parameter sent on the token request, for authorization servers that choose the API from it rather than from resource, such as Auth0 (the API Identifier). Empty: not sent.

## PUT /api/mcp/client/{id}: request body (cont. 10)

- aws_sigv4: any. For aws_sigv4 clients only. Omitted preserves the stored configuration; when sent, it replaces the stored block. On an enabled client a change applies at once: a persistent connection (needs_session_stickiness true) reconnects with the new signing settings, and a per-call client signs its next call with them. A disabled client stores the change and uses it when it is enabled again. A masked plain-text value round-tripped from a prior GET keeps the stored value; an env. or vault. reference is stored as sent. If applying it fails, the change is still stored and the response is 200 with status partial_success. An HTTP or SSE persistent connection keeps its current settings until it reconnects; an openapi client is rebuilt from scratch, so its tool calls fail until a rebuild succeeds. POST /api/mcp/client/{id}/reconnect retries.
  - region: one of: string, object, required. AWS region requests are signed for, such as us-east-1 or us-gov-west-1. Supports env.VAR_NAME and vault.path references. A value from a reference is redacted in API responses; a literal is returned as set.
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - service: string. SigV4 signing name. Empty: bedrock-agentcore (AgentCore Gateway). aws-mcp for the AWS MCP Server, lambda for Lambda function URLs, execute-api for API Gateway.. One of: , bedrock-agentcore, aws-mcp, lambda, execute-api
