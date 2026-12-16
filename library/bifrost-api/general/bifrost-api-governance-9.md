---
title: "Governance: GET /api/governance/customers/{customer_id}: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/customers/{customer_id}: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-8.md
  - by-subject/bifrost-api/general/bifrost-api-governance-10.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/customers/{customer_id}: responses (cont. 3).

## GET /api/governance/customers/{customer_id}: responses (cont. 3)

      - rotated_at: string or null (date-time). Timestamp of the most recent value rotation. Absent if the key has never been rotated.
      - provider_configs: array of VirtualKeyProviderConfig, required
      - mcp_configs: array of VirtualKeyMCPConfig, required
      - team_id: string
      - customer_id: string
      - business_unit_id: string. Owning business unit. At most one of team_id, customer_id and business_unit_id is set.
      - agent_grants: array of object. Agents this key may use. With no grants, the key may use no agent.
      - rate_limit_id: string
      - calendar_aligned: boolean, required
      - allow_all_providers: boolean. When true, this virtual key may use every configured provider. provider_configs still apply as optional per-provider overrides (budgets, rate limits, model allow/blacklists, key selection); a provider without a config gets all models, all keys, and no per-provider limits.
      - relay_configs: array of object. Relays this key may call and which of their routes. With none, the key may call no relay.
      - relay_grants: array of object. Deprecated: use relay_configs. The relays this key may call on every route; a relay granted on only some routes is left out.. Deprecated

## GET /api/governance/customers/{customer_id}: responses (cont. 4)

      - disable_content_logging: boolean or null. The key's own content-logging decision. Absent or null inherits client.disable_content_logging. true keeps request and response content out of the log store and out of OpenTelemetry export for this key's traffic; other observability connectors follow their own disable_content_logging until they adopt the trace mark. false forces content into the log store even when the client setting is true; observability connectors keep following their own disable_content_logging. When content logging ends up disabled for a request, the log row is still written without content; with client.retain_content_in_object_storage on and an object-storage-backed log store, the full payload is then kept there as hidden content that the API and UI never serve. When client.allow_per_request_content_storage_override is on, the x-bf-disable-content-logging request header still takes precedence over this value for the log store.
      - team: Team. Team configuration
      - customer: Customer. Customer configuration
      - budgets: array of Budget. Budget quotas assigned directly to this virtual key
      - rate_limit: RateLimit. Rate limit configuration
      - assigned_user: object or null. The user this virtual key is assigned to, or null when it is assigned to a team, a customer, or nothing. Read-only and resolved per request. Enterprise only; always null in the open-source build, which has no user directory. Omitted entirely when the assignee lookup could not be completed, so null always means "nobody is assigned" and an absent field means "not known" - clients should refetch the assignee for the key rather than reading its absence as unassigned.
      - config_hash: string, required
      - created_by_user_id: string. User that created this virtual key, when available
      - created_at: string (date-time), required
      - updated_at: string (date-time), required
    - profile: object
    - config: object
    - claims: object

## GET /api/governance/customers/{customer_id}: responses (cont. 5)

    - config_hash: string or null
    - created_at: string (date-time)
    - updated_at: string (date-time)
  - virtual_keys: array of VirtualKey or null. Virtual keys owned by this customer. Omitted or returned as null by the paginated list endpoint (GET /api/governance/customers with limit/offset/search), which reports virtual_key_count instead; use the single-customer endpoint to retrieve the keys themselves.
    - (fields of VirtualKey listed above)
  - virtual_key_count: integer. Number of virtual keys owned by this customer. Always populated.
  - config_hash: string
  - created_at: string (date-time)
  - updated_at: string (date-time)

Response 404: Customer not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
