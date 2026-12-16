---
title: "MCP: POST /api/mcp/client: request body (cont. 25)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 25)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-13.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-15.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 25).

## POST /api/mcp/client: request body (cont. 25)

    - service: string. SigV4 signing name. Empty: bedrock-agentcore (AgentCore Gateway). aws-mcp for the AWS MCP Server, lambda for Lambda function URLs, execute-api for API Gateway.. One of: , bedrock-agentcore, aws-mcp, lambda, execute-api
    - role_arn: one of: string, object. IAM role to assume before signing. Omitted: requests are signed with Bifrost's own identity from the default credential chain (environment, EKS Pod Identity, IRSA, instance profile). Supports env.VAR_NAME and vault.path references.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - external_id: one of: string, object. External ID for the AssumeRole call, when the role's trust policy requires one. Requires role_arn. Supports env.VAR_NAME and vault.path references. Always masked in API responses, also when entered as a literal. On update, sending the mask back keeps the stored value, also when role_arn changes; send the new external ID when the new role needs a different one. On create, send the value itself or a reference.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - session_name: one of: string, object. Role session name, 2 to 64 of letters, digits and +=,.@_-. Empty: bifrost-session. Requires role_arn. Supports env.VAR_NAME and vault.path references.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses

## POST /api/mcp/client: request body (cont. 26)

  - per_user_discovery: boolean. Per-user auth types only (per_user_oauth, per_user_headers, token_exchange), and not for connection_type "openapi". When true, each caller's tools, prompts and resources are discovered with their own credential when they connect, and the client keeps no admin credential or discovery of its own: the admin's verification only checks the server. Every caller is served their own tools, prompts, resources and resource templates, the MCP gateway (/mcp) included, and a caller who has not connected yet is offered the client's <name>-connect tool. When false or omitted, every caller is served what was discovered with the admin credential.. Default: false
  - user_headers: object, map of string to string. Used only at create time when auth_type is per_user_headers. A sample set of header values the admin supplies so Bifrost can run a one-time upstream verify and discover the tool list. The create call also keeps them as the client's admin discovery credential, as POST /api/mcp/client/{id}/verify-headers does, used only for periodic and on-demand (POST /api/mcp/client/{id}/refresh-tools) tool-list refresh. Keeping them is best effort: if storing the credential fails, the client is still created. Each end-user submits their own values at runtime.
  - stdio_config: object, required. STDIO configuration (required for STDIO connection type)
    - command: string. Executable command to run
    - args: array of string. Command line arguments
    - envs: array of string. Environment variables required
- variant 4: any and any and any and any and any and any and any and any and object
  - client_id: string. Unique identifier for the MCP client (optional, auto-generated if not provided)
  - name: string, required. Display name for the MCP client
