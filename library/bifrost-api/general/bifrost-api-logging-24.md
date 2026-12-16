---
title: "Logging: GET /api/logs/filterdata: responses (cont. 21)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/filterdata: responses (cont. 21)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-23.md
  - by-subject/bifrost-api/general/bifrost-api-logging-25.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/filterdata: responses (cont. 21).

## GET /api/logs/filterdata: responses (cont. 21)

      - per_user_header_keys: array of string. For per_user_headers clients only. The list of header names each end-user must supply via the inline-401 flow. Header values themselves are stored per-user in a separate table (surfaced on /api/mcp/sessions).
      - token_exchange: any. For token_exchange clients only. client_id and client_secret are redacted in this response.
      - client_credentials: any and one of: object, object and any and any. For client_credentials clients only, including the token_url, auth_method and signing_algorithm chosen on save. client_id, client_secret and private_key are redacted in this response.
      - aws_sigv4: any. For aws_sigv4 clients only. external_id is always redacted in this response. region, role_arn and session_name are redacted when held in an env or vault reference and otherwise returned as set.
      - per_user_discovery: boolean. When true, each caller's tools, prompts and resources are discovered with their own credential, and the client keeps no admin credential or discovery of its own. The list response's tools are then the names seen in callers' discoveries (see callers_by_tool).. Default: false
      - disabled: boolean. Whether the client is intentionally disabled. When true, the client has no active connection or workers and its tools are not available for inference.. Default: false
      - require_public_target: boolean. Server-set. True when the client was registered over the management API with no admin credential check (dashboard auth unconfigured). Every connection to the MCP server (initial, reconnect, per-call) must then resolve to a public address. Ignored in create/update request bodies and never cleared once set.. Default: false
      - max_protocol_version: string. Newest MCP protocol version Bifrost offers this server. "" follows the global mcp_max_protocol_version client config; "auto" uses the newest version Bifrost supports.. One of: , auto, 2026-07-28, 2025-11-25, 2025-06-18

## GET /api/logs/filterdata: responses (cont. 22)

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
  - relay_configs: array of object. Relays this key may call and which of their routes. With none, the key may call no relay.
    - virtual_key_id: string, required
    - relay_name: string, required
    - routes: array of string. Routes of the relay allowed, as allowed_models works - ["*"] for every route, including calls no route matches, route IDs for only those routes, and omitted or [] for none.
    - created_at: string (date-time)
  - relay_grants: array of object. Deprecated: use relay_configs. The relays this key may call on every route; a relay granted on only some routes is left out.. Deprecated
    - virtual_key_id: string, required
    - relay_name: string, required
    - created_at: string (date-time)
