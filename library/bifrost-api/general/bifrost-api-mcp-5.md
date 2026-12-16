---
title: "MCP: POST /api/mcp/client: request body (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-4.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-6.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 7).

## POST /api/mcp/client: request body (cont. 7)

    - private_key: one of: string, object. PEM RSA or EC private key. Bifrost authenticates with private_key_jwt, a client assertion signed with this key, instead of a secret. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - key_id: string. kid header of the client assertion. Requires private_key.
    - signing_algorithm: string. Client assertion signing algorithm. Empty: chosen from the key on save, the ES algorithm for an EC key's curve, or for an RSA key the first RSA algorithm the authorization server advertises, else RS256; the stored value is the one chosen. With an env. or vault. private_key the key is not read on save, so empty means RS256: set it (for example ES256 for an EC key) when the authorization server does not accept RS256. Requires private_key.. One of: , RS256, RS384, RS512, PS256, PS384, PS512, ES256, ES384, ES512
    - assertion_audience: string. aud of the client assertion (https; http only on a loopback host). Empty: the token endpoint. Changing it requires a masked plain-text private_key to be resent; an env. or vault. reference is kept. Requires private_key.
    - scopes: array of string. Scopes to request, sent space-joined.
    - resource: string. Resource indicator (RFC 8707) sent on the token request. Omitted: the MCP server URL. Empty string: not sent.
    - audience: string. audience parameter sent on the token request, for authorization servers that choose the API from it rather than from resource, such as Auth0 (the API Identifier). Empty: not sent.
  - aws_sigv4: any. Required when creating a client with auth_type "aws_sigv4". Not accepted for connection_type "stdio". headers and allowed_extra_headers cannot name Authorization or any X-Amz-* header, which the signer sets (400).

## POST /api/mcp/client: request body (cont. 8)

    - region: one of: string, object, required. AWS region requests are signed for, such as us-east-1 or us-gov-west-1. Supports env.VAR_NAME and vault.path references. A value from a reference is redacted in API responses; a literal is returned as set.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - service: string. SigV4 signing name. Empty: bedrock-agentcore (AgentCore Gateway). aws-mcp for the AWS MCP Server, lambda for Lambda function URLs, execute-api for API Gateway.. One of: , bedrock-agentcore, aws-mcp, lambda, execute-api
    - role_arn: one of: string, object. IAM role to assume before signing. Omitted: requests are signed with Bifrost's own identity from the default credential chain (environment, EKS Pod Identity, IRSA, instance profile). Supports env.VAR_NAME and vault.path references.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - external_id: one of: string, object. External ID for the AssumeRole call, when the role's trust policy requires one. Requires role_arn. Supports env.VAR_NAME and vault.path references. Always masked in API responses, also when entered as a literal. On update, sending the mask back keeps the stored value, also when role_arn changes; send the new external ID when the new role needs a different one. On create, send the value itself or a reference.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - session_name: one of: string, object. Role session name, 2 to 64 of letters, digits and +=,.@_-. Empty: bifrost-session. Requires role_arn. Supports env.VAR_NAME and vault.path references.
