---
title: "MCP: GET /api/mcp/clients: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/clients: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-38.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-40.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/clients: responses (cont. 6).

## GET /api/mcp/clients: responses (cont. 6)

      - signing_algorithm: string. Client assertion signing algorithm. Empty: chosen from the key on save, the ES algorithm for an EC key's curve, or for an RSA key the first RSA algorithm the authorization server advertises, else RS256; the stored value is the one chosen. With an env. or vault. private_key the key is not read on save, so empty means RS256: set it (for example ES256 for an EC key) when the authorization server does not accept RS256. Requires private_key.. One of: , RS256, RS384, RS512, PS256, PS384, PS512, ES256, ES384, ES512
      - assertion_audience: string. aud of the client assertion (https; http only on a loopback host). Empty: the token endpoint. Changing it requires a masked plain-text private_key to be resent; an env. or vault. reference is kept. Requires private_key.
      - scopes: array of string. Scopes to request, sent space-joined.
      - resource: string. Resource indicator (RFC 8707) sent on the token request. Omitted: the MCP server URL. Empty string: not sent.
      - audience: string. audience parameter sent on the token request, for authorization servers that choose the API from it rather than from resource, such as Auth0 (the API Identifier). Empty: not sent.
    - aws_sigv4: any. For aws_sigv4 clients only. external_id is always redacted in this response. region, role_arn and session_name are redacted when held in an env or vault reference and otherwise returned as set.
      - region: one of: string, object, required. AWS region requests are signed for, such as us-east-1 or us-gov-west-1. Supports env.VAR_NAME and vault.path references. A value from a reference is redacted in API responses; a literal is returned as set.
      - service: string. SigV4 signing name. Empty: bedrock-agentcore (AgentCore Gateway). aws-mcp for the AWS MCP Server, lambda for Lambda function URLs, execute-api for API Gateway.. One of: , bedrock-agentcore, aws-mcp, lambda, execute-api

## GET /api/mcp/clients: responses (cont. 7)

      - role_arn: one of: string, object. IAM role to assume before signing. Omitted: requests are signed with Bifrost's own identity from the default credential chain (environment, EKS Pod Identity, IRSA, instance profile). Supports env.VAR_NAME and vault.path references.
      - external_id: one of: string, object. External ID for the AssumeRole call, when the role's trust policy requires one. Requires role_arn. Supports env.VAR_NAME and vault.path references. Always masked in API responses, also when entered as a literal. On update, sending the mask back keeps the stored value, also when role_arn changes; send the new external ID when the new role needs a different one. On create, send the value itself or a reference.
      - session_name: one of: string, object. Role session name, 2 to 64 of letters, digits and +=,.@_-. Empty: bifrost-session. Requires role_arn. Supports env.VAR_NAME and vault.path references.
    - per_user_discovery: boolean. When true, each caller's tools, prompts and resources are discovered with their own credential, and the client keeps no admin credential or discovery of its own. The list response's tools are then the names seen in callers' discoveries (see callers_by_tool).. Default: false
    - disabled: boolean. Whether the client is intentionally disabled. When true, the client has no active connection or workers and its tools are not available for inference.. Default: false
    - require_public_target: boolean. Server-set. True when the client was registered over the management API with no admin credential check (dashboard auth unconfigured). Every connection to the MCP server (initial, reconnect, per-call) must then resolve to a public address. Ignored in create/update request bodies and never cleared once set.. Default: false
