---
title: "Governance: GET /api/governance/virtual-keys: responses (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/virtual-keys: responses (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-53.md
  - by-subject/bifrost-api/general/bifrost-api-governance-55.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/virtual-keys: responses (cont. 9).

## GET /api/governance/virtual-keys: responses (cont. 9)

  - config_hash: string, required
  - created_by_user_id: string. User that created this virtual key, when available
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- count: integer, required
- total_count: integer (int64), required. Total number of virtual keys matching the query
- limit: integer, required. Page size used for the response
- offset: integer, required. Page offset used for the response

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/governance/virtual-keys

Create virtual key

Creates a new virtual key with the specified configuration.

Operation ID: createVirtualKey. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/governance/virtual-keys: request body

Required: yes.

Content type: application/json. Schema: CreateVirtualKeyRequest
Create virtual key request

- name: string, required
- description: string
- metadata: object, map of string to string. Custom key/value metadata for cost attribution (for example cost_center, project, owner, environment). Keys are 1-256 characters of letters, digits, '.', '_' and '-' and may not be system-reserved (isAsyncRequest, bifrost_alb_*); values are strings of at most 512 characters; at most 50 entries.
- provider_configs: array of object. Provider configurations. When allow_all_providers is omitted or false, an empty list allows no providers (deny-by-default); when true, providers without a config are allowed with all models and keys.
  - provider: string
  - weight: number or null. Weight for load balancing. Null means excluded from weighted routing. A negative weight is rejected with 400; when every weight is 0, the first configured provider is picked.
  - allowed_models: array of string. Allowlist. ["*"] allows every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
  - blacklisted_models: array of string. Denylist, which wins over the allowlist. ["*"] blocks every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name. An empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
  - budgets: array of CreateBudgetRequest. Provider-specific budget quotas. Use this array instead of the removed singular budget or budget_id fields.
    - id: string. Updates only. ID of an existing budget on this entity to update in place; an ID that belongs to another entity is rejected with 400. When omitted, an existing budget is matched by reset_duration.
    - max_limit: number, required
    - reset_duration: string, required
