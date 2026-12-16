---
title: "Governance: GET /api/governance/teams: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/teams: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-38.md
  - by-subject/bifrost-api/general/bifrost-api-governance-40.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/teams: responses (cont. 1).

## GET /api/governance/teams: responses (cont. 1)

- teams: array of Team
  - id: string
  - name: string
  - customer_id: string
  - customer: Customer. Customer configuration
    - id: string
    - name: string
    - budget_id: string
    - budget: Budget. Budget configuration
      - id: string, required
      - max_limit: number, required. Maximum budget in dollars
      - reset_duration: string, required. Reset duration (e.g., "30s", "5m", "1h", "1d", "1w", "1M", "1Q")
      - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
      - last_reset: string (date-time), required
      - current_usage: number, required
      - override_amount: number. Additional spend added on top of max_limit while the override is active. Omitted when no override is set.
      - override_mode: string. How long the override stays active. cycles keeps it active for a finite number of reset windows; forever keeps it active until it is removed. Omitted when no override is set.. One of: cycles, forever
      - override_cycles_remaining: integer. Reset windows the override is still valid for, including the current one. Positive only for cycles mode; recomputed from the original grant on every reset, never decremented in place.
      - override_cycles_total: integer. Number of reset windows the current cycles override was granted for. Immutable for the life of the grant.
      - override_anchor_reset: string (date-time). Reset-window boundary at which the current cycles override was granted. Immutable for the life of the grant.
      - team_id: string. Team that owns this budget, when the budget is team-scoped
      - virtual_key_id: string. Virtual key that owns this budget, when the budget is virtual-key-scoped
      - provider_config_id: integer. Provider config that owns this budget, when the budget is provider-config-scoped
      - config_hash: string or null, required
      - created_at: string (date-time), required

## GET /api/governance/teams: responses (cont. 2)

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
      - agent_grants: array of object. Agents this key may use. With no grants, the key may use no agent.
