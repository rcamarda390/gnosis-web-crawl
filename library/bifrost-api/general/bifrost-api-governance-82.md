---
title: "Governance: PUT /api/governance/virtual-keys/{vk_id}: responses (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/virtual-keys/{vk_id}: responses (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-81.md
  - by-subject/bifrost-api/general/bifrost-api-governance-83.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/virtual-keys/{vk_id}: responses (cont. 9).

## PUT /api/governance/virtual-keys/{vk_id}: responses (cont. 9)

      - virtual_keys: array of VirtualKey or null. Virtual keys owned by this customer. Omitted or returned as null by the paginated list endpoint (GET /api/governance/customers with limit/offset/search), which reports virtual_key_count instead; use the single-customer endpoint to retrieve the keys themselves.
      - virtual_key_count: integer. Number of virtual keys owned by this customer. Always populated.
      - config_hash: string
      - created_at: string (date-time)
      - updated_at: string (date-time)
    - budgets: array of Budget. Budgets owned by this team
      - (fields of Budget listed above)
    - virtual_keys: array of VirtualKey or null. Virtual keys assigned to this team. This field may be omitted or returned as null in some responses (for example, when a team is embedded inside a virtual-key response) to avoid nested virtual_keys recursion.
      - (recursive: VirtualKey)
    - profile: object
    - config: object
    - claims: object
    - config_hash: string or null
    - created_at: string (date-time)
    - updated_at: string (date-time)
  - customer: Customer. Customer configuration
    - (fields of Customer listed above)
  - budgets: array of Budget. Budget quotas assigned directly to this virtual key
    - (fields of Budget listed above)
  - rate_limit: RateLimit. Rate limit configuration
    - (fields of RateLimit listed above)
  - assigned_user: object or null. The user this virtual key is assigned to, or null when it is assigned to a team, a customer, or nothing. Read-only and resolved per request. Enterprise only; always null in the open-source build, which has no user directory. Omitted entirely when the assignee lookup could not be completed, so null always means "nobody is assigned" and an absent field means "not known" - clients should refetch the assignee for the key rather than reading its absence as unassigned.
    - id: string, required
    - name: string, required
    - email: string, required

## PUT /api/governance/virtual-keys/{vk_id}: responses (cont. 10)

  - config_hash: string, required
  - created_by_user_id: string. User that created this virtual key, when available
  - created_at: string (date-time), required
  - updated_at: string (date-time), required

Response 400: Bad request. Schema: BifrostError

Response 404: Virtual key not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/governance/virtual-keys/{vk_id}

Delete virtual key

Deletes a virtual key.

Operation ID: deleteVirtualKey. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/governance/virtual-keys/{vk_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| vk_id | path | yes | string | Virtual key ID |

### DELETE /api/governance/virtual-keys/{vk_id}: responses

Response 200: Virtual key deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Virtual key not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override

Set virtual key budget override

Sets or replaces the spending override on one of a virtual key's budgets. The override is additive —
while it is active the budget is enforced against max_limit + override_amount — and it leaves the
budget's base limit, current usage, and reset schedule untouched.

Use mode: cycles with a cycles count to grant extra spend for a finite number of reset windows
(the current window counts as the first), or mode: forever to keep the override until it is deleted.
A finite grant is anchored to the budget's current reset window, so every node in a cluster derives the
same number of remaining cycles and a config reload cannot resurrect a spent one.

Operation ID: updateVirtualKeyBudgetOverride. Auth: ManagementBearerAuth or BasicAuth.
