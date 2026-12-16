---
title: "Governance: POST /api/governance/pricing-overrides: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/pricing-overrides: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-25.md
  - by-subject/bifrost-api/general/bifrost-api-governance-27.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/pricing-overrides: request body (cont. 2).

## POST /api/governance/pricing-overrides: request body (cont. 2)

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
  - input_cost_per_token_flex_above_272k_tokens: number
  - output_cost_per_token_above_272k_tokens: number
  - output_cost_per_token_above_272k_tokens_priority: number
  - output_cost_per_token_flex_above_272k_tokens: number
  - input_cost_per_token_above_272k_tokens_ultrafast: number
  - output_cost_per_token_above_272k_tokens_ultrafast: number
  - cache_creation_input_token_cost: number
  - cache_read_input_token_cost: number
  - cache_creation_input_token_cost_above_200k_tokens: number
  - cache_read_input_token_cost_above_200k_tokens: number
  - cache_read_input_token_cost_above_200k_tokens_priority: number
  - cache_creation_input_token_cost_above_1hr: number

## POST /api/governance/pricing-overrides: request body (cont. 3)

  - cache_creation_input_token_cost_above_1hr_above_200k_tokens: number
  - cache_creation_input_token_cost_above_100k_tokens: number
  - cache_read_input_token_cost_above_100k_tokens: number
  - cache_creation_input_token_cost_above_1hr_above_100k_tokens: number
  - cache_creation_input_audio_token_cost: number
  - cache_read_input_token_cost_priority: number
  - cache_read_input_token_cost_ultrafast: number
  - cache_read_input_token_cost_flex: number
  - cache_read_input_image_token_cost: number
  - cache_read_input_token_cost_above_272k_tokens: number
  - cache_read_input_token_cost_above_272k_tokens_priority: number
  - cache_read_input_token_cost_flex_above_272k_tokens: number
  - cache_read_input_token_cost_above_272k_tokens_ultrafast: number
  - cache_creation_input_token_cost_above_272k_tokens: number
  - cache_creation_input_token_cost_flex: number
  - cache_creation_input_token_cost_flex_above_272k_tokens: number
  - cache_creation_input_token_cost_priority: number
  - cache_creation_input_token_cost_above_272k_tokens_priority: number. Cache creation above 272k context for priority (OpenAI Fast mode) requests.
  - cache_creation_input_token_cost_ultrafast: number
  - cache_creation_input_token_cost_above_272k_tokens_ultrafast: number
  - cache_creation_input_token_cost_fast: number. Fast mode (Anthropic) cache rate - flat across the full context window, no tiering.
  - cache_creation_input_token_cost_above_1hr_fast: number. Fast mode (Anthropic) cache rate - flat across the full context window, no tiering.
  - cache_creation_input_token_cost_above_12hr: number. Cache creation cost for OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_above_272k_tokens: number. Cache creation above 272k context for OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_priority: number. Priority cache creation cost for OpenAI 12h TTL entries.
