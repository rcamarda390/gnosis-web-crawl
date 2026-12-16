---
title: "Governance: PUT /api/governance/virtual-keys/{vk_id}: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/virtual-keys/{vk_id}: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-75.md
  - by-subject/bifrost-api/general/bifrost-api-governance-77.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/virtual-keys/{vk_id}: request body.

## PUT /api/governance/virtual-keys/{vk_id}: request body

Required: yes.

Content type: application/json. Schema: UpdateVirtualKeyRequest
Update virtual key request

- name: string
- description: string
- metadata: object or null, map of string to string. Replaces the key's metadata as a whole. Omit (or send null) to leave it unchanged; send {} to clear it. Keys are 1-256 characters of letters, digits, '.', '_' and '-' and may not be system-reserved (isAsyncRequest, bifrost_alb_*); values are strings of at most 512 characters; at most 50 entries.
- provider_configs: array of object
  - id: integer
  - provider: string
  - weight: number or null. Weight for load balancing. Null means excluded from weighted routing. A negative weight is rejected with 400; when every weight is 0, the first configured provider is picked.
  - allowed_models: array of string. Allowlist. ["*"] allows every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
  - blacklisted_models: array of string. Denylist, which wins over the allowlist. ["*"] blocks every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
  - budgets: array of CreateBudgetRequest. Provider-specific budget quotas. Replaces all budgets for that provider config when provided; the removed singular budget and budget_id fields are not request fields.
    - id: string. Updates only. ID of an existing budget on this entity to update in place; an ID that belongs to another entity is rejected with 400. When omitted, an existing budget is matched by reset_duration.
    - max_limit: number, required
    - reset_duration: string, required
    - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.

## PUT /api/governance/virtual-keys/{vk_id}: request body (cont. 1)

      - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
  - rate_limit: UpdateRateLimitRequest. Update rate limit request
    - token_max_limit: integer (int64)
    - token_reset_duration: string
    - request_max_limit: integer (int64)
    - request_reset_duration: string
  - model_budgets: array of object. Full desired set of per-model budgets and rate limits under this provider. model_name must be a concrete model (not *), unique within the provider; at most 100 entries.
    - model_name: string, required
    - budgets: array of CreateBudgetRequest
      - (fields of CreateBudgetRequest listed above)
    - rate_limit: UpdateRateLimitRequest. Update rate limit request
      - (fields of UpdateRateLimitRequest listed above)
  - key_ids: array of string. Provider API key IDs allowed for this config. ["*"] allows every key for the provider; an empty or omitted array denies all keys.
- mcp_configs: array of object
  - id: integer
  - mcp_client_name: string
  - tools_to_execute: array of string
- team_id: string or null. Owning team. Setting it clears customer_id and business_unit_id; null or "" clears the owner. At most one of the three owner fields may name an owner.
- customer_id: string or null. Owning customer. Setting it clears team_id and business_unit_id; null or "" clears the owner.
- business_unit_id: string or null. Owning business unit. Setting it clears team_id and customer_id; null or "" clears the owner.
- agent_grants: array of object. Agents this virtual key may use. Omit to leave grants unchanged; send [] to clear all grants. Duplicate or unknown agent names are rejected with 400.
  - agent_name: string, required
