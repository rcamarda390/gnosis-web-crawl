---
title: "Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-31.md
  - by-subject/bifrost-api/general/bifrost-api-governance-33.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 5).

## PUT /api/governance/pricing-overrides/{id}: request body (cont. 5)

  - output_cost_per_image_above_1024_and_1536_pixels: number
  - output_cost_per_image_above_1536_and_1024_pixels: number
  - output_cost_per_image_above_2048_and_2048_pixels: number
  - output_cost_per_image_above_4096_and_4096_pixels: number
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

## PUT /api/governance/pricing-overrides/{id}: request body (cont. 6)

  - input_cost_per_token_voice_live: number. Azure Voice Live input rate per text token, used on Voice Live turns in place of input_cost_per_token. Each _voice_live rate falls back to its normal rate when unset.
  - output_cost_per_token_voice_live: number
  - cache_read_input_token_cost_voice_live: number
  - input_cost_per_audio_token_voice_live: number
  - output_cost_per_audio_token_voice_live: number
  - input_cost_per_standard_speech_audio_token_voice_live: number. Azure Voice Live rate per input audio token handled by Azure speech to text.
  - output_cost_per_standard_speech_audio_token_voice_live: number. Azure Voice Live rate per output audio token from an Azure standard voice.
  - input_cost_per_custom_speech_audio_token_voice_live: number
  - output_cost_per_custom_speech_audio_token_voice_live: number
  - output_cost_per_avatar_second: number. Rate per billable second a realtime avatar runs.
  - output_cost_per_custom_avatar_second: number. Rate per billable second a custom avatar runs. Falls back to output_cost_per_avatar_second when unset.
  - output_cost_per_video_per_second_480p: number. Per-second output rate for 480p video. Matched on the short edge of the generated video's size; falls back to output_cost_per_video_per_second when unset.
  - output_cost_per_video_per_second_720p: number. Per-second output rate for 720p video. Matched on the short edge of the generated video's size; falls back to output_cost_per_video_per_second when unset.
  - output_cost_per_video_per_second_1024p: number. Per-second output rate for 1024p video. Matched on the short edge of the generated video's size; falls back to output_cost_per_video_per_second when unset.
  - output_cost_per_video_per_second_1080p: number. Per-second output rate for 1080p video. Matched on the short edge of the generated video's size; falls back to output_cost_per_video_per_second when unset.
