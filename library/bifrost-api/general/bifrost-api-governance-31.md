---
title: "Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-30.md
  - by-subject/bifrost-api/general/bifrost-api-governance-32.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 3).

## PUT /api/governance/pricing-overrides/{id}: request body (cont. 3)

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

## PUT /api/governance/pricing-overrides/{id}: request body (cont. 4)

  - cache_creation_input_token_cost_fast: number. Fast mode (Anthropic) cache rate - flat across the full context window, no tiering.
  - cache_creation_input_token_cost_above_1hr_fast: number. Fast mode (Anthropic) cache rate - flat across the full context window, no tiering.
  - cache_creation_input_token_cost_above_12hr: number. Cache creation cost for OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_above_272k_tokens: number. Cache creation above 272k context for OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_priority: number. Priority cache creation cost for OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_above_272k_tokens_priority: number. Cache creation above 272k context for priority requests with OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_flex: number. Flex cache creation cost for OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_above_272k_tokens_flex: number. Cache creation above 272k context for flex requests with OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_ultrafast: number. Ultrafast cache creation cost for OpenAI 12h TTL entries.
  - cache_creation_input_token_cost_above_12hr_above_272k_tokens_ultrafast: number. Cache creation above 272k context for ultrafast requests with OpenAI 12h TTL entries.
  - cache_read_input_token_cost_fast: number. Fast mode (Anthropic) cache rate - flat across the full context window, no tiering.
  - input_cost_per_image: number
  - input_cost_per_pixel: number
  - output_cost_per_image: number
  - output_cost_per_pixel: number
  - output_cost_per_image_premium_image: number
  - output_cost_per_image_above_512_and_512_pixels: number
  - output_cost_per_image_above_512_and_512_pixels_and_premium_image: number
  - output_cost_per_image_above_1024_and_1024_pixels: number
  - output_cost_per_image_above_1024_and_1024_pixels_and_premium_image: number
