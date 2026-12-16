---
title: "Governance: PUT /api/governance/virtual-keys/{vk_id}: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/virtual-keys/{vk_id}: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-76.md
  - by-subject/bifrost-api/general/bifrost-api-governance-78.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/virtual-keys/{vk_id}: request body (cont. 2).

## PUT /api/governance/virtual-keys/{vk_id}: request body (cont. 2)

- budgets: array of CreateBudgetRequest. Budget quotas assigned directly to this virtual key. Replaces all direct virtual-key budgets when provided; the removed singular budget and budget_id fields are not request fields.
  - (fields of CreateBudgetRequest listed above)
- rate_limit: UpdateRateLimitRequest. Update rate limit request
  - (fields of UpdateRateLimitRequest listed above)
- is_active: boolean
- calendar_aligned: boolean
- allow_all_providers: boolean. When true, this virtual key may use every configured provider. provider_configs remain optional per-provider overrides. Omit to leave the current setting unchanged.
- relay_configs: array of object. Replaces the key's relay access. Omit to leave it unchanged; [] clears it. Each relay_name must be an existing relay and each route ID one of its routes; an unknown or duplicate name is rejected with 400.
  - relay_name: string, required
  - routes: array of string. Routes of the relay allowed, as allowed_models works - ["*"] for every route, including calls no route matches, route IDs for only those routes, and omitted or [] for none.
- relay_grants: array of object. Deprecated: use relay_configs. Replaces the key's relay access with each named relay on every route; ignored when relay_configs is sent.. Deprecated
  - relay_name: string, required

## PUT /api/governance/virtual-keys/{vk_id}: request body (cont. 3)

- disable_content_logging: boolean or null. Tri-state. Omit to leave the current decision unchanged, null to clear it back to inheriting client.disable_content_logging, true to keep content out of the log store and out of OpenTelemetry export (other observability connectors follow their own disable_content_logging until they adopt the trace mark), false to force content into the log store. When content logging ends up disabled for a request, the log row is still written without content; with client.retain_content_in_object_storage on and an object-storage-backed log store, the full payload is then kept there as hidden content that the API and UI never serve. When client.allow_per_request_content_storage_override is on, the x-bf-disable-content-logging request header still takes precedence over this value for the log store.
- reset_budget_usage: boolean. When true, zeroes current usage on the budgets reconciled by this update. The reset window is left alone: last_reset only ever advances, and never as a side effect of a configuration write, so the current window keeps its existing start and end.
- expires_at: string. RFC3339 timestamp to set a new expiry (must be in the future), empty string to clear an existing expiry, omitted to leave it unchanged.
- delete_after_expire: boolean or null. Override client.delete_expired_virtual_keys for this key. true or false set it, null resets the key to inherit the client setting, omitted leaves it unchanged. A value requires an expiry; clearing expires_at resets it to inherit.

## PUT /api/governance/virtual-keys/{vk_id}: responses

Response 200: Virtual key updated successfully

Content type: application/json. Schema: VirtualKeyResponse
Virtual key operation response
