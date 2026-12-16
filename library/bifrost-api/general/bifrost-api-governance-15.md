---
title: "Governance: GET /api/governance/model-configs: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/model-configs: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-14.md
  - by-subject/bifrost-api/general/bifrost-api-governance-16.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/model-configs: responses (cont. 3).

## GET /api/governance/model-configs: responses (cont. 3)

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
- count: integer. Number of model configs in this response
- total_count: integer. Number of model configs matching the query before limit and offset. Equals count on the unpaged path.
- limit: integer. Page size applied after clamping (default 25, maximum 100). On the unpaged path, the number of model configs returned.
- offset: integer. Offset applied; 0 on the unpaged path.

Response 500: Internal server error. Schema: BifrostError

## POST /api/governance/model-configs

Create model config

Creates a new model configuration with budget and rate limit settings.

scope: "user" is rejected with 403. It is retired as a creatable scope — per-model
budgets for a person are now declared on an access profile and materialize per user as
access_profile-scoped limits. Existing user-scoped rows keep working and stay editable
through the update endpoint.

Operation ID: createModelConfig. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/governance/model-configs: request body

Required: yes.

Content type: application/json. Schema: CreateModelConfigRequest
Request to create a new model config

- model_name: string, required. Name of the model (required). Use * to match all models.
- provider: string. Provider name (optional - applies to all providers if not specified)
- scope: string. Scope where this limit applies. Defaults to global. project targets a governance project (Enterprise only). The legacy user scope is refused on create; use an access profile instead.. One of: global, virtual_key, project. Default: "global"
- scope_id: string. ID of the scope target, for example a virtual key id or a project id. Required when scope is not global.
- budgets: array of CreateBudgetRequest. Budget lines for this limit. Each entry must have a unique reset_duration.
  - id: string. Updates only. ID of an existing budget on this entity to update in place; an ID that belongs to another entity is rejected with 400. When omitted, an existing budget is matched by reset_duration.
  - max_limit: number, required
  - reset_duration: string, required
  - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
    - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
- rate_limit: CreateRateLimitRequest. Create rate limit request
  - token_max_limit: integer (int64)
  - token_reset_duration: string
  - request_max_limit: integer (int64)
  - request_reset_duration: string

## POST /api/governance/model-configs: responses

Response 200: Model config created successfully

Content type: application/json. Schema: ModelConfigResponse
Response containing a created/updated model config
