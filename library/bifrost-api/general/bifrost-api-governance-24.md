---
title: "Governance: GET /api/governance/pricing-overrides: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/pricing-overrides: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-23.md
  - by-subject/bifrost-api/general/bifrost-api-governance-25.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/pricing-overrides: responses (cont. 6).

## GET /api/governance/pricing-overrides: responses (cont. 6)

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
    - output_cost_per_video_per_second_4k: number. Per-second output rate for 4K video. Matched on the short edge of the generated video's size; falls back to output_cost_per_video_per_second when unset.

## GET /api/governance/pricing-overrides: responses (cont. 7)

    - output_cost_per_video_token: number. Per-token output rate for video, for providers that meter generated video in tokens (BytePlus Seedance bills on the task's completion_tokens). Takes precedence over output_cost_per_token for video output tokens. When no token rate applies (unset or zero), video output falls back to the per-second video rates.
    - web_search_cost_per_request: number. Cost per server-side web search call, billed from usage.tool_usage.web_search.num_requests.
    - input_cost_per_query: number. Per-query rate for rerank models. One query covers up to 100 document chunks, so a request over that many chunks bills as several queries.
    - code_interpreter_cost_per_session: number
    - inference_geo_us_multiplier: number. Anthropic data-residency multiplier applied when usage.inference_geo == "us".
    - cost_per_request: number. Flat fee added once per billed request, on top of any usage-based cost.
    - ocr_cost_per_page: number
    - annotation_cost_per_page: number
    - off_peak_cost_multiplier: number. Multiplier applied to every usage-based charge when the request falls outside the windows declared in peak_hours. Every other rate on this object is the peak (higher) price, so this can only scale downward — e.g. 0.5 for a 50% off-peak discount. Flat per-request and per-query fees are not discounted. A discount applies only when the RESOLVED pricing row carries both this field and peak_hours. A patch may supply one and inherit the other from the model's datasheet entry, so setting this alone still discounts when the datasheet already declares a schedule; it bills at peak only when neither source provides one.
    - peak_hours: object. Recurring weekly windows during which the model is billed at its peak (base) rates. Any instant outside every window is off-peak and is discounted by off_peak_cost_multiplier. Peak vs off-peak is decided by the request's start time, so a stream crossing a boundary bills entirely at its start-time rate.
