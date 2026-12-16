---
title: "Governance: POST /api/governance/customers: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/customers: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-5.md
  - by-subject/bifrost-api/general/bifrost-api-governance-7.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/customers: responses (cont. 2).

## POST /api/governance/customers: responses (cont. 2)

    - virtual_key_id: string. Virtual key that owns this budget, when the budget is virtual-key-scoped
    - provider_config_id: integer. Provider config that owns this budget, when the budget is provider-config-scoped
    - config_hash: string or null, required
    - created_at: string (date-time), required
    - updated_at: string (date-time), required
  - teams: array of Team
    - id: string
    - name: string
    - customer_id: string
    - customer: Customer. Customer configuration
      - (recursive: Customer)
    - budgets: array of Budget. Budgets owned by this team
      - (fields of Budget listed above)
    - virtual_keys: array of VirtualKey or null. Virtual keys assigned to this team. This field may be omitted or returned as null in some responses (for example, when a team is embedded inside a virtual-key response) to avoid nested virtual_keys recursion.
      - id: string, required
      - name: string, required
      - value: string, required
      - description: string
      - metadata: object, map of string to string. Custom key/value metadata attached to the key (for example cost_center, project, owner, environment). Omitted when the key has none.
      - is_active: boolean, required
      - expires_at: string or null (date-time). Expiry timestamp. Requests using this virtual key are rejected once it passes. Null or absent means the key never expires.
      - delete_after_expire: boolean or null. Per-key override for client.delete_expired_virtual_keys. Absent or null inherits the client setting; true or false decide for this key whether the daily cleanup job deletes it once expires_at has passed.
      - previous_value_expires_at: string or null (date-time). When set, the pre-rotation key value continues to authenticate until this timestamp (rotation grace period, configured via client vk_rotation_cooldown). Absent when no grace window is active.

## POST /api/governance/customers: responses (cont. 3)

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
