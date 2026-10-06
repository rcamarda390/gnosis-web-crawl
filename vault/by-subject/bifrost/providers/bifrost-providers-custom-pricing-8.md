---
title: "Custom Pricing: Audio and video costs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Pricing: Audio and video costs."
relates_to: ["bifrost-providers-custom-pricing", "bifrost-providers-custom-pricing-7", "bifrost-providers-custom-pricing-9"]
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Pricing: Audio and video costs.

## Audio and video costs

| Field | Description |
| - | - |
| `input_cost_per_audio_token` | Cost per audio input token |
| `input_cost_per_audio_per_second` | Cost per second of audio input |
| `input_cost_per_second` | Cost per second of input (generic) |
| `input_cost_per_video_per_second` | Cost per second of video input |
| `output_cost_per_audio_token` | Cost per audio output token |
| `output_cost_per_second` | Cost per second of audio output |
| `output_cost_per_video_per_second` | Cost per second of video output |
| `output_cost_per_video_per_second_480p` | Cost per second of 480p video output |
| `output_cost_per_video_per_second_720p` | Cost per second of 720p video output |
| `output_cost_per_video_per_second_1024p` | Cost per second of 1024p video output |
| `output_cost_per_video_per_second_1080p` | Cost per second of 1080p video output |
| `output_cost_per_video_per_second_4k` | Cost per second of 4K video output |
| `input_cost_per_video_per_second_above_128k_tokens` | Video input cost above 128k context |
| `input_cost_per_audio_per_second_above_128k_tokens` | Audio input cost above 128k context |

The resolution-banded video rates are matched on the short edge of the generated video's size, so `1920x1080` and `1080x1920` both resolve to `output_cost_per_video_per_second_1080p`. A size matching no band falls back to `output_cost_per_video_per_second`, then `output_cost_per_second`. The resolved rate is multiplied by the number of clips the job returned.

## Other costs

<Info>`input_cost_per_query` and `cost_per_request` are available in **Bifrost v2.0.0 and above**.</Info>

| Field | Description |
| - | - |
| `search_context_cost_per_query` | Cost per web search context query |
| `input_cost_per_query` | Cost per rerank query. One query covers up to 100 document chunks, so a larger request bills as several. Does not apply to Vertex, which bills content-size-derived ranking units |
| `code_interpreter_cost_per_session` | Cost per code interpreter session |
| `inference_geo_us_multiplier` | Data-residency cost multiplier applied when a request is served from a US inference region |
| `cost_per_request` | Flat fee added once per billed request, on top of any usage-based cost |

## OCR costs

| Field | Description |
| - | - |
| `ocr_cost_per_page` | Cost per page processed by OCR |
| `annotation_cost_per_page` | Cost per annotated page |
