---
title: "Governance: POST /api/governance/model-configs: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/model-configs: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-16.md
  - by-subject/bifrost-api/general/bifrost-api-governance-18.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/model-configs: responses (cont. 3).

## POST /api/governance/model-configs: responses (cont. 3)

  - budget: Budget. Budget configuration
    - (fields of Budget listed above)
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
  - created_at: string (date-time). When this model config was created
  - updated_at: string (date-time). When this model config was last updated

Response 400: Bad request. Schema: BifrostError

Response 403: The requested scope cannot be assigned to a new limit. Returned for scope: "user", which is retired in favour of access-profile per-model budgets.. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/model-configs/{mc_id}

Get model config

Returns a specific model configuration by ID.

Operation ID: getModelConfig. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/governance/model-configs/{mc_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| mc_id | path | yes | string | Model config ID |

## GET /api/governance/model-configs/{mc_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

## GET /api/governance/model-configs/{mc_id}: responses (cont. 1)

- model_config: ModelConfig. Model configuration with budget and rate limit settings
  - id: string. Unique identifier for the model config
  - model_name: string. Name of the model. Use * to match all models.
  - provider: string. Provider name (optional - applies to all providers if not specified)
  - scope: string. Scope where this limit applies. global covers all traffic; virtual_key scopes to a single virtual key; project scopes to a governance project (Enterprise only); access_profile rows are materialized from an access profile and are read-only here, editable only through the profile's own override endpoints (Enterprise only); user is a legacy per-user scope that can no longer be created (Enterprise only).. One of: global, virtual_key, project, access_profile, user. Default: "global"
  - scope_id: string, nullable. ID of the scope target — a virtual key ID for virtual_key, a user access profile ID for access_profile, a user ID for legacy user rows. Required when scope is not global.
  - scope_name: string, nullable. Resolved human-readable name of the scope target (read-only, set by server).
  - source_type: string. What materialized this limit, when it was not authored directly — e.g. access_profile. Read-only; omitted for limits with no upstream source.
  - source_id: string. ID of the source named by source_type (read-only).
  - source_name: string. Human-readable label for source_id (read-only).
  - calendar_aligned: boolean. When true, all budgets reset at clean calendar boundaries (midnight UTC for day, Monday for week, 1st for month, Jan 1 for year).. Default: false
  - budgets: array of Budget. Budget configurations for this model limit. Each entry must have a unique reset_duration.
    - id: string, required
    - max_limit: number, required. Maximum budget in dollars
    - reset_duration: string, required. Reset duration (e.g., "30s", "5m", "1h", "1d", "1w", "1M", "1Q")
