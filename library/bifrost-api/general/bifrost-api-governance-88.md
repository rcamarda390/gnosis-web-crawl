---
title: "Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-87.md
  - by-subject/bifrost-api/general/bifrost-api-governance-89.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 6).

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 6)

      - prompts_to_expose: array of string, nullable. Prompts (by the server's own name) served through Bifrost's MCP gateway. Omitted, null or ["*"] => all prompts; [] => none.
      - resources_to_expose: array of string, nullable. Resource URIs and URI templates served through Bifrost's MCP gateway. Omitted, null or ["*"] => all; [] => none.
      - tool_pricing: object, map of string to number (double). Per-tool cost in USD for execution. Key is the tool name, value is the cost per execution. Example: {"read_file": 0.001, "write_file": 0.002}
      - allow_by_default: boolean. When true, this MCP client's tools are accessible to all virtual keys without requiring explicit per-key assignment. All tools are allowed by default. If a virtual key has an explicit MCP config for this client, that config takes precedence and overrides this behaviour.. Default: false
      - allow_on_all_virtual_keys: boolean. Deprecated earlier name of allow_by_default, returned with the same value.. Deprecated
      - per_user_header_keys: array of string. For per_user_headers clients only. The list of header names each end-user must supply via the inline-401 flow. Header values themselves are stored per-user in a separate table (surfaced on /api/mcp/sessions).
      - token_exchange: any. For token_exchange clients only. client_id and client_secret are redacted in this response.
      - client_credentials: any and one of: object, object and any and any. For client_credentials clients only, including the token_url, auth_method and signing_algorithm chosen on save. client_id, client_secret and private_key are redacted in this response.
      - aws_sigv4: any. For aws_sigv4 clients only. external_id is always redacted in this response. region, role_arn and session_name are redacted when held in an env or vault reference and otherwise returned as set.

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 7)

      - per_user_discovery: boolean. When true, each caller's tools, prompts and resources are discovered with their own credential, and the client keeps no admin credential or discovery of its own. The list response's tools are then the names seen in callers' discoveries (see callers_by_tool).. Default: false
      - disabled: boolean. Whether the client is intentionally disabled. When true, the client has no active connection or workers and its tools are not available for inference.. Default: false
      - require_public_target: boolean. Server-set. True when the client was registered over the management API with no admin credential check (dashboard auth unconfigured). Every connection to the MCP server (initial, reconnect, per-call) must then resolve to a public address. Ignored in create/update request bodies and never cleared once set.. Default: false
      - max_protocol_version: string. Newest MCP protocol version Bifrost offers this server. "" follows the global mcp_max_protocol_version client config; "auto" uses the newest version Bifrost supports.. One of: , auto, 2026-07-28, 2025-11-25, 2025-06-18
    - tools_to_execute: array of string, required
  - team_id: string
  - customer_id: string
  - business_unit_id: string. Owning business unit. At most one of team_id, customer_id and business_unit_id is set.
  - agent_grants: array of object. Agents this key may use. With no grants, the key may use no agent.
    - virtual_key_id: string, required
    - agent_name: string, required
    - created_at: string (date-time)
  - rate_limit_id: string
  - calendar_aligned: boolean, required
  - allow_all_providers: boolean. When true, this virtual key may use every configured provider. provider_configs still apply as optional per-provider overrides (budgets, rate limits, model allow/blacklists, key selection); a provider without a config gets all models, all keys, and no per-provider limits.
