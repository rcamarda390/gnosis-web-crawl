---
title: "Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-68.md
  - by-subject/bifrost-api/general/bifrost-api-governance-70.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 6).

## POST /api/governance/virtual-keys/rotate: responses (cont. 6)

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

## POST /api/governance/virtual-keys/rotate: responses (cont. 7)

  - relay_configs: array of object. Relays this key may call and which of their routes. With none, the key may call no relay.
    - virtual_key_id: string, required
    - relay_name: string, required
    - routes: array of string. Routes of the relay allowed, as allowed_models works - ["*"] for every route, including calls no route matches, route IDs for only those routes, and omitted or [] for none.
    - created_at: string (date-time)
  - relay_grants: array of object. Deprecated: use relay_configs. The relays this key may call on every route; a relay granted on only some routes is left out.. Deprecated
    - virtual_key_id: string, required
    - relay_name: string, required
    - created_at: string (date-time)
  - disable_content_logging: boolean or null. The key's own content-logging decision. Absent or null inherits client.disable_content_logging. true keeps request and response content out of the log store and out of OpenTelemetry export for this key's traffic; other observability connectors follow their own disable_content_logging until they adopt the trace mark. false forces content into the log store even when the client setting is true; observability connectors keep following their own disable_content_logging. When content logging ends up disabled for a request, the log row is still written without content; with client.retain_content_in_object_storage on and an object-storage-backed log store, the full payload is then kept there as hidden content that the API and UI never serve. When client.allow_per_request_content_storage_override is on, the x-bf-disable-content-logging request header still takes precedence over this value for the log store.
  - team: Team. Team configuration
    - id: string
    - name: string
    - customer_id: string
    - customer: Customer. Customer configuration
      - id: string
      - name: string
      - budget_id: string
      - budget: Budget. Budget configuration
      - teams: array of Team
