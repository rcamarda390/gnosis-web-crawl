---
title: "Governance: GET /api/governance/teams/{team_id}: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/teams/{team_id}: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-43.md
  - by-subject/bifrost-api/general/bifrost-api-governance-45.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/teams/{team_id}: responses (cont. 2).

## GET /api/governance/teams/{team_id}: responses (cont. 2)

      - created_at: string (date-time), required
      - updated_at: string (date-time), required
    - teams: array of Team
      - (recursive: Team)
    - virtual_keys: array of VirtualKey or null. Virtual keys owned by this customer. Omitted or returned as null by the paginated list endpoint (GET /api/governance/customers with limit/offset/search), which reports virtual_key_count instead; use the single-customer endpoint to retrieve the keys themselves.
      - id: string, required
      - name: string, required
      - value: string, required
      - description: string
      - metadata: object, map of string to string. Custom key/value metadata attached to the key (for example cost_center, project, owner, environment). Omitted when the key has none.
      - is_active: boolean, required
      - expires_at: string or null (date-time). Expiry timestamp. Requests using this virtual key are rejected once it passes. Null or absent means the key never expires.
      - delete_after_expire: boolean or null. Per-key override for client.delete_expired_virtual_keys. Absent or null inherits the client setting; true or false decide for this key whether the daily cleanup job deletes it once expires_at has passed.
      - previous_value_expires_at: string or null (date-time). When set, the pre-rotation key value continues to authenticate until this timestamp (rotation grace period, configured via client vk_rotation_cooldown). Absent when no grace window is active.
      - rotated_at: string or null (date-time). Timestamp of the most recent value rotation. Absent if the key has never been rotated.
      - provider_configs: array of VirtualKeyProviderConfig, required
      - mcp_configs: array of VirtualKeyMCPConfig, required
      - team_id: string
      - customer_id: string
      - business_unit_id: string. Owning business unit. At most one of team_id, customer_id and business_unit_id is set.

## GET /api/governance/teams/{team_id}: responses (cont. 3)

      - agent_grants: array of object. Agents this key may use. With no grants, the key may use no agent.
      - rate_limit_id: string
      - calendar_aligned: boolean, required
      - allow_all_providers: boolean. When true, this virtual key may use every configured provider. provider_configs still apply as optional per-provider overrides (budgets, rate limits, model allow/blacklists, key selection); a provider without a config gets all models, all keys, and no per-provider limits.
      - relay_configs: array of object. Relays this key may call and which of their routes. With none, the key may call no relay.
      - relay_grants: array of object. Deprecated: use relay_configs. The relays this key may call on every route; a relay granted on only some routes is left out.. Deprecated
      - disable_content_logging: boolean or null. The key's own content-logging decision. Absent or null inherits client.disable_content_logging. true keeps request and response content out of the log store and out of OpenTelemetry export for this key's traffic; other observability connectors follow their own disable_content_logging until they adopt the trace mark. false forces content into the log store even when the client setting is true; observability connectors keep following their own disable_content_logging. When content logging ends up disabled for a request, the log row is still written without content; with client.retain_content_in_object_storage on and an object-storage-backed log store, the full payload is then kept there as hidden content that the API and UI never serve. When client.allow_per_request_content_storage_override is on, the x-bf-disable-content-logging request header still takes precedence over this value for the log store.
      - team: Team. Team configuration
      - customer: Customer. Customer configuration
      - budgets: array of Budget. Budget quotas assigned directly to this virtual key
      - rate_limit: RateLimit. Rate limit configuration
