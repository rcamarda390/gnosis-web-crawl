---
title: "Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-85.md
  - by-subject/bifrost-api/general/bifrost-api-governance-87.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 2).

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 2)

    - blacklisted_models: array of string, required. Denylist, which wins over the allowlist. ["*"] blocks every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
    - allow_all_keys: boolean, required
    - rate_limit_id: string
    - budgets: array of Budget. Budget quotas assigned to this provider config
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

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 3)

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
