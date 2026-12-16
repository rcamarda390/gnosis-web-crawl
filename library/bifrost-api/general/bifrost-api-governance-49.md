---
title: "Governance: GET /api/governance/virtual-keys: parameters (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/virtual-keys: parameters (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-48.md
  - by-subject/bifrost-api/general/bifrost-api-governance-50.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/virtual-keys: parameters (cont. 1).

## GET /api/governance/virtual-keys: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| sort_by | query | no | string | Field to sort by. budget_used orders by the share of budget used on the key's fullest budget, against its limit plus any active override, then by amount spent. budget_spent orders by the most spent on any one budget, then by share used. budget_limit orders by the largest budget limit plus any active override, comparing amounts across reset windows as they are, then by amount spent. Both use the budgets the response shows, so a key governed by an access profile sorts by the profile's budgets, and keys with no budget come last in either order. rate_limit_used orders by the fuller of the token and request windows, rate_limit_tokens and rate_limit_requests by the tokens or requests used in the current window, and rate_limit_token_limit and rate_limit_request_limit by the largest token or request limit. They use the rate limit the response shows, and keys with nothing to compare come last. One of: name, budget_used, budget_spent, budget_limit, rate_limit_used, rate_limit_tokens, rate_limit_requests, rate_limit_token_limit, rate_limit_request_limit, created_at, status |
| order | query | no | string | Sort order One of: asc, desc |
| export | query | no | boolean | If true, uses the export page bounds: limit defaults to 10,000 and is capped at 10,000 instead of 100. Default: false |
| exclude_access_profile_managed_virtual | query | no | boolean | If true, excludes virtual keys managed by access profiles Default: false |
| exclude_assigned_virtual_keys | query | no | boolean | If true, excludes virtual keys that already have a user assignment (enterprise only; ignored on OSS builds). Default: false |
| for_user_assignment | query | no | boolean | If true, excludes virtual keys assigned to any team, customer, access profile or user, for user-assignment pickers (enterprise only; ignored on OSS builds). Default: false |

## GET /api/governance/virtual-keys: responses

Response 200: Successful response

Content type: application/json. Schema: ListVirtualKeysResponse
List virtual keys response

- virtual_keys: array of VirtualKey, required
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
    - id: integer, required
    - virtual_key_id: string, required
    - provider: string, required
    - weight: number or null, required. Weight for provider load balancing. Null means excluded from weighted routing. A negative weight is rejected with 400; when every weight is 0, the first configured provider is picked.
    - allowed_models: array of string, required. Allowlist. ["*"] allows every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
