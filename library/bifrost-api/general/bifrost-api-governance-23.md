---
title: "Governance: GET /api/governance/pricing-overrides: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/pricing-overrides: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-22.md
  - by-subject/bifrost-api/general/bifrost-api-governance-24.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/pricing-overrides: responses (cont. 4).

## GET /api/governance/pricing-overrides: responses (cont. 4)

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
    - output_cost_per_image_above_1024_and_1536_pixels: number
    - output_cost_per_image_above_1536_and_1024_pixels: number
    - output_cost_per_image_above_2048_and_2048_pixels: number
    - output_cost_per_image_above_4096_and_4096_pixels: number

## GET /api/governance/pricing-overrides: responses (cont. 5)

    - output_cost_per_image_above_4_megapixels: number
    - output_cost_per_image_above_8_megapixels: number
    - output_cost_per_image_above_16_megapixels: number
    - output_cost_per_image_above_32_megapixels: number
    - output_cost_per_image_above_64_megapixels: number
    - output_cost_per_image_low_quality: number
    - output_cost_per_image_medium_quality: number
    - output_cost_per_image_high_quality: number
    - output_cost_per_image_auto_quality: number
    - output_cost_per_image_above_1024_and_1024_pixels_low_quality: number
    - output_cost_per_image_above_1024_and_1536_pixels_low_quality: number
    - output_cost_per_image_above_1536_and_1024_pixels_low_quality: number
    - output_cost_per_image_above_1024_and_1024_pixels_medium_quality: number
    - output_cost_per_image_above_1024_and_1536_pixels_medium_quality: number
    - output_cost_per_image_above_1536_and_1024_pixels_medium_quality: number
    - output_cost_per_image_above_1024_and_1024_pixels_high_quality: number
    - output_cost_per_image_above_1024_and_1536_pixels_high_quality: number
    - output_cost_per_image_above_1536_and_1024_pixels_high_quality: number
    - output_cost_per_image_above_1024_and_1024_pixels_standard_quality: number
    - output_cost_per_image_above_1024_and_1536_pixels_standard_quality: number
    - output_cost_per_image_above_1536_and_1024_pixels_standard_quality: number
    - input_cost_per_image_token: number
    - output_cost_per_image_token: number
    - input_cost_per_audio_token: number
    - input_cost_per_audio_per_second: number
    - input_cost_per_second: number
    - input_cost_per_video_per_second: number
    - output_cost_per_audio_token: number
    - output_cost_per_video_per_second: number
    - output_cost_per_second: number
    - input_cost_per_token_voice_live: number. Azure Voice Live input rate per text token, used on Voice Live turns in place of input_cost_per_token. Each _voice_live rate falls back to its normal rate when unset.
