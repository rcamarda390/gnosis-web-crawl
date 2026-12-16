---
title: "Governance: GET /api/governance/virtual-keys/{vk_id}: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/virtual-keys/{vk_id}: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-71.md
  - by-subject/bifrost-api/general/bifrost-api-governance-73.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/virtual-keys/{vk_id}: responses (cont. 2).

## GET /api/governance/virtual-keys/{vk_id}: responses (cont. 2)

      - virtual_key_id: string. Virtual key that owns this budget, when the budget is virtual-key-scoped
      - provider_config_id: integer. Provider config that owns this budget, when the budget is provider-config-scoped
      - config_hash: string or null, required
      - created_at: string (date-time), required
      - updated_at: string (date-time), required
    - rate_limit: RateLimit. Rate limit configuration
      - id: string, required
      - token_max_limit: integer (int64)
      - token_reset_duration: string
      - token_current_usage: integer (int64), required
      - token_last_reset: string (date-time), required
      - request_max_limit: integer or null (int64)
      - request_reset_duration: string or null
      - request_current_usage: integer (int64), required
      - request_last_reset: string (date-time), required
      - config_hash: string or null, required
      - created_at: string (date-time), required
      - updated_at: string (date-time), required
    - model_budgets: array of object. Per-model budgets and rate limits under this provider.
      - model_name: string, required
      - budgets: array of Budget
      - rate_limit: RateLimit. Rate limit configuration
    - keys: array of TableKey or null, required. Associated API keys for this provider config. Always null in the quota endpoint — keys are intentionally not loaded here to keep the response lean and avoid exposing sensitive credentials. Use the admin virtual-key API to inspect actual key assignments.
      - id: integer
      - name: string
      - provider_id: integer
      - provider: string
      - key_id: string
      - value: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - models: array of string
      - weight: number or null

## GET /api/governance/virtual-keys/{vk_id}: responses (cont. 3)

      - enabled: boolean or null. Default: true
      - use_for_batch_api: boolean or null. Default: false
      - created_at: string (date-time)
      - updated_at: string (date-time)
      - config_hash: string or null
      - azure_endpoint: one of: one of: string, object, null
      - azure_client_id: one of: one of: string, object, null
      - azure_client_secret: one of: one of: string, object, null
      - azure_tenant_id: one of: one of: string, object, null
      - vertex_project_id: one of: one of: string, object, null
      - vertex_project_number: one of: one of: string, object, null
      - vertex_region: one of: one of: string, object, null
      - vertex_auth_credentials: one of: one of: string, object, null
      - bedrock_access_key: one of: one of: string, object, null
      - bedrock_secret_key: one of: one of: string, object, null
      - bedrock_session_token: one of: one of: string, object, null
      - bedrock_region: one of: one of: string, object, null
      - bedrock_arn: one of: one of: string, object, null
  - mcp_configs: array of VirtualKeyMCPConfig, required
    - id: integer, required
    - virtual_key_id: string, required
    - mcp_client_id: integer, required
    - mcp_client: MCPClientConfig, required. Full MCP client configuration (used in responses)
      - client_id: string. Unique identifier for the MCP client
      - name: string. Display name for the MCP client
      - is_code_mode_client: boolean. Whether this client is available in code mode
      - server_type_on_slug: string. Code mode on this client's own /mcp/<slug> endpoint; "inherit" follows is_code_mode_client. One of: inherit, enabled, disabled
      - connection_type: string. Connection type for MCP client. openapi synthesizes an in-process MCP server from an OpenAPI/Swagger document (see openapi_config): every supported operation becomes a tool whose call is proxied as an HTTP request to the described API.. One of: http, stdio, sse, inprocess, openapi
