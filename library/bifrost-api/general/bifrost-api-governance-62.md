---
title: "Governance: GET /api/governance/virtual-keys/quota: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/virtual-keys/quota: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-61.md
  - by-subject/bifrost-api/general/bifrost-api-governance-63.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/virtual-keys/quota: responses (cont. 2).

## GET /api/governance/virtual-keys/quota: responses (cont. 2)

  - override_anchor_reset: string (date-time). Reset-window boundary at which the current cycles override was granted. Immutable for the life of the grant.
  - team_id: string. Team that owns this budget, when the budget is team-scoped
  - virtual_key_id: string. Virtual key that owns this budget, when the budget is virtual-key-scoped
  - provider_config_id: integer. Provider config that owns this budget, when the budget is provider-config-scoped
  - config_hash: string or null, required
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
  - per_model_usage: array of object, required. Per-model actual usage within this budget's current cycle
    - model: string, required. The model name
    - provider: string. Provider that served the model; omitted when unknown
    - total_requests: integer (int64), required. Number of requests to this model in the cycle
    - total_tokens: integer (int64), required. Total tokens consumed by this model in the cycle
    - total_cost: number, required. Total cost in dollars for this model in the cycle
  - source_type: string. What governs this budget when it did not come from the virtual key's own rows — e.g. access_profile. Omitted when there is nothing to disambiguate.
  - source_id: string. ID of the source named by source_type.
  - source_name: string. Human-readable label for source_id.
- rate_limit: one of: RateLimit, null, required. The single effective rate limit for this key. For a key managed by an enterprise access profile this is the tightest-per-dimension merge of every profile governing the key, and carries the real usage. Kept for readers that expect one value; see rate_limits for the unmerged list.
  - variant 1: RateLimit. Rate limit configuration
    - id: string, required
    - token_max_limit: integer (int64)
    - token_reset_duration: string
    - token_current_usage: integer (int64), required
    - token_last_reset: string (date-time), required

## GET /api/governance/virtual-keys/quota: responses (cont. 3)

    - request_max_limit: integer or null (int64)
    - request_reset_duration: string or null
    - request_current_usage: integer (int64), required
    - request_last_reset: string (date-time), required
    - config_hash: string or null, required
    - created_at: string (date-time), required
    - updated_at: string (date-time), required
- rate_limits: array of RateLimit and object, required. Every rate limit rate_limit was merged from, each tagged with its source, so a caller can see which one is actually binding rather than only the merged result. A user may hold several enterprise access profiles at once, each contributing its own rate limit, so this can carry more than one entry. Always present; empty when the key has no rate limit at all.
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
  - source_type: string. What governs this rate limit — e.g. access_profile.
  - source_id: string. ID of the source named by source_type.
  - source_name: string. Human-readable label for source_id.
- provider_configs: array of VirtualKeyProviderConfig or null, required. Per-provider budget quotas and rate limits (provider-level splits and limits)
  - id: integer, required
  - virtual_key_id: string, required
  - provider: string, required
  - weight: number or null, required. Weight for provider load balancing. Null means excluded from weighted routing. A negative weight is rejected with 400; when every weight is 0, the first configured provider is picked.
