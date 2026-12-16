---
title: "Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-69.md
  - by-subject/bifrost-api/general/bifrost-api-governance-71.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 8).

## POST /api/governance/virtual-keys/rotate: responses (cont. 8)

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

## POST /api/governance/virtual-keys/rotate: responses (cont. 9)

  - config_hash: string, required
  - created_by_user_id: string. User that created this virtual key, when available
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- errors: object, map of string to string. Map of virtual key ID to failure reason for keys that could not be rotated

Response 400: Invalid request (empty or missing IDs). Schema: BifrostError

Response 500: All requested rotations failed; per-ID reasons are reported in errors

Content type: application/json. Schema: object

- message: string, required
- virtual_keys: array of VirtualKey, required. Always empty when every rotation failed
  - (fields of VirtualKey listed above)
- errors: object, map of string to string, required. Map of virtual key ID to failure reason

## GET /api/governance/virtual-keys/{vk_id}

Get virtual key

Returns a specific virtual key by ID.

Operation ID: getVirtualKey. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/governance/virtual-keys/{vk_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| vk_id | path | yes | string | Virtual key ID |
| from_memory | query | no | boolean | If true, returns virtual key from in-memory cache instead of database Default: false |
| redact_values | query | no | boolean | If true, each virtual key's value is masked to its first and last 4 characters (for example `sk-b************************1234`). Works with every other parameter, including from_memory. Default: false |
