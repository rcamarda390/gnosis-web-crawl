---
title: "Governance: POST /api/governance/virtual-keys: responses (cont. 10)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys: responses (cont. 10)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-60.md
  - by-subject/bifrost-api/general/bifrost-api-governance-62.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys: responses (cont. 10).

## POST /api/governance/virtual-keys: responses (cont. 10)

  - config_hash: string, required
  - created_by_user_id: string. User that created this virtual key, when available
  - created_at: string (date-time), required
  - updated_at: string (date-time), required

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/virtual-keys/quota

Get virtual key quota

Returns the overall budget and rate limit quota for the authenticated virtual key,
as well as per-provider and per-model budgets and rate limits (with current usage).
Each budget also carries the actual per-model usage for its current cycle.
This is a self-service endpoint - no admin authentication required.
The virtual key value itself (provided via header) is the credential.
During an active rotation grace window (client vk_rotation_cooldown), the
previous key value also authenticates until previous_value_expires_at.
An expired virtual key is rejected with 403; an inactive one still returns
its quota with is_active false.

Operation ID: getVirtualKeyQuota. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or VirtualKeyAzureAuth.

## GET /api/governance/virtual-keys/quota: responses

Response 200: Successful response

Content type: application/json. Schema: VirtualKeyQuotaResponse
Virtual key quota response (self-service, no admin auth required)

## GET /api/governance/virtual-keys/quota: responses (cont. 1)

- virtual_key_name: string, required. Name of the virtual key
- is_active: boolean, required. Whether the virtual key is active
- budgets: array of Budget and object or null, required. Overall budget quotas for this virtual key. Each budget also carries the actual per-model spend (from request logs) accumulated in its current cycle.
  - id: string, required
  - max_limit: number, required. Maximum budget in dollars
  - reset_duration: string, required. Reset duration (e.g., "30s", "5m", "1h", "1d", "1w", "1M", "1Q")
  - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
    - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
  - last_reset: string (date-time), required
  - current_usage: number, required
  - override_amount: number. Additional spend added on top of max_limit while the override is active. Omitted when no override is set.
  - override_mode: string. How long the override stays active. cycles keeps it active for a finite number of reset windows; forever keeps it active until it is removed. Omitted when no override is set.. One of: cycles, forever
  - override_cycles_remaining: integer. Reset windows the override is still valid for, including the current one. Positive only for cycles mode; recomputed from the original grant on every reset, never decremented in place.
  - override_cycles_total: integer. Number of reset windows the current cycles override was granted for. Immutable for the life of the grant.
