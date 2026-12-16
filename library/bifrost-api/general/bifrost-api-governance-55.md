---
title: "Governance: POST /api/governance/virtual-keys: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-54.md
  - by-subject/bifrost-api/general/bifrost-api-governance-56.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys: request body (cont. 1).

## POST /api/governance/virtual-keys: request body (cont. 1)

    - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
      - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
  - rate_limit: CreateRateLimitRequest. Create rate limit request
    - token_max_limit: integer (int64)
    - token_reset_duration: string
    - request_max_limit: integer (int64)
    - request_reset_duration: string
  - model_budgets: array of object. Per-model budgets and rate limits under this provider. model_name must be a concrete model (not *), unique within the provider; at most 100 entries.
    - model_name: string, required
    - budgets: array of CreateBudgetRequest
      - (fields of CreateBudgetRequest listed above)
    - rate_limit: CreateRateLimitRequest. Create rate limit request
      - (fields of CreateRateLimitRequest listed above)
  - key_ids: array of string. Provider API key IDs allowed for this config. ["*"] allows every key for the provider; an empty or omitted array denies all keys.
- mcp_configs: array of object. MCP configurations (empty means no MCP tools allowed, deny-by-default)
  - mcp_client_name: string
  - tools_to_execute: array of string
- team_id: string. Owning team. At most one of team_id, customer_id and business_unit_id may be set.
- customer_id: string. Owning customer. At most one of team_id, customer_id and business_unit_id may be set.
- business_unit_id: string. Owning business unit. At most one of team_id, customer_id and business_unit_id may be set.

## POST /api/governance/virtual-keys: request body (cont. 2)

- agent_grants: array of object. Agents this virtual key may use (empty or omitted means no agents allowed, deny-by-default). Duplicate or unknown agent names are rejected with 400.
  - agent_name: string, required
- budgets: array of CreateBudgetRequest. Budget quotas assigned directly to this virtual key. Use this array instead of the removed singular budget or budget_id fields.
  - (fields of CreateBudgetRequest listed above)
- rate_limit: CreateRateLimitRequest. Create rate limit request
  - (fields of CreateRateLimitRequest listed above)
- is_active: boolean
- calendar_aligned: boolean. Default: false
- allow_all_providers: boolean. When true, this virtual key may use every configured provider. provider_configs remain optional per-provider overrides for budgets, rate limits, model allow/blacklists, and key selection.. Default: false
- relay_configs: array of object. Relays this key may call and which of their routes; with none, the key may call no relay. Each relay_name must be an existing relay and each route ID one of its routes; an unknown or duplicate name is rejected with 400.
  - relay_name: string, required
  - routes: array of string. Routes of the relay allowed, as allowed_models works - ["*"] for every route, including calls no route matches, route IDs for only those routes, and omitted or [] for none.
- relay_grants: array of object. Deprecated: use relay_configs. Grants each named relay on every route; ignored when relay_configs is sent.. Deprecated
  - relay_name: string, required
