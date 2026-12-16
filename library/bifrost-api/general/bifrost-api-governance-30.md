---
title: "Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-29.md
  - by-subject/bifrost-api/general/bifrost-api-governance-31.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 1).

## PUT /api/governance/pricing-overrides/{id}: request body (cont. 1)

- name: string. Human-readable label
- scope_kind: PricingOverrideScopeKind. Scope that determines which requests a pricing override applies to. The virtual_key* family is checked before the user* family during cost resolution, which is checked before the provider/global scopes; within a family, more identifiers present means a more specific match.. One of: global, provider, provider_key, virtual_key, virtual_key_provider, virtual_key_provider_key, user, user_provider, user_provider_key
- user_id: string or null. Required for user* scopes. When the request sends scope_kind, every scope ID is reset, so resend each one the resulting scope requires. Without scope_kind, omit to keep the existing value; null clears it.
- virtual_key_id: string or null. Required for virtual_key* scopes. When the request sends scope_kind, every scope ID is reset, so resend each one the resulting scope requires. Without scope_kind, omit to keep the existing value; null clears it.
- provider_id: string or null. Required for provider, virtual_key_provider, and user_provider scopes. When the request sends scope_kind, every scope ID is reset, so resend each one the resulting scope requires. Without scope_kind, omit to keep the existing value; null clears it.
- provider_key_id: string or null. Required for provider_key, virtual_key_provider_key, and user_provider_key scopes. When the request sends scope_kind, every scope ID is reset, so resend each one the resulting scope requires. Without scope_kind, omit to keep the existing value; null clears it.
- match_type: string. One of: exact, wildcard
- pattern: string. Model name or wildcard prefix ending with * (e.g. "claude-3*")
- request_types: array of PricingOverrideRequestType. Request types this override applies to.
- patch: PricingPatch. Pricing fields to override. All non-null fields are applied. Usage-based values are costs per unit in USD. cost_per_request is a flat fee in USD applied once per billed request.

## PUT /api/governance/pricing-overrides/{id}: request body (cont. 2)

  - input_cost_per_token: number
  - output_cost_per_token: number
  - input_cost_per_token_batches: number
  - output_cost_per_token_batches: number
  - input_cost_per_token_priority: number
  - output_cost_per_token_priority: number
  - input_cost_per_token_ultrafast: number
  - output_cost_per_token_ultrafast: number
  - input_cost_per_token_flex: number
  - output_cost_per_token_flex: number
  - input_cost_per_token_decisions: number. Input token cost for decision requests. A decision rate always wins over input_cost_per_token, whether it comes from the datasheet or an override; input_cost_per_token is only the fallback when no decision rate is set.
  - output_cost_per_token_decisions: number. Output token cost for decision requests. A decision rate always wins over output_cost_per_token, whether it comes from the datasheet or an override; output_cost_per_token is only the fallback when no decision rate is set.
  - input_cost_per_token_fast: number. Fast mode (Anthropic research preview). Flat rate across the full context window - no 128k/200k/272k tiering.
  - output_cost_per_token_fast: number. Fast mode (Anthropic research preview). Flat rate across the full context window - no 128k/200k/272k tiering.
  - input_cost_per_character: number
  - input_cost_per_token_above_128k_tokens: number
  - input_cost_per_image_above_128k_tokens: number
  - input_cost_per_video_per_second_above_128k_tokens: number
  - input_cost_per_audio_per_second_above_128k_tokens: number
  - output_cost_per_token_above_128k_tokens: number
  - input_cost_per_token_above_100k_tokens: number
  - output_cost_per_token_above_100k_tokens: number
  - input_cost_per_token_above_200k_tokens: number
  - input_cost_per_token_above_200k_tokens_priority: number
  - output_cost_per_token_above_200k_tokens: number
  - output_cost_per_token_above_200k_tokens_priority: number
  - input_cost_per_token_above_272k_tokens: number
  - input_cost_per_token_above_272k_tokens_priority: number
