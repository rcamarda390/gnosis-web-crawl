---
title: "Custom Pricing: Audio and video costs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Audio and video costs."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-7.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-9.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Audio and video costs.

## Audio and video costs

| Field | Description |
| - | - |
| input_cost_per_audio_token | Cost per audio input token |
| input_cost_per_audio_per_second | Cost per second of audio input |
| input_cost_per_second | Cost per second of input (generic) |
| input_cost_per_video_per_second | Cost per second of video input |
| output_cost_per_audio_token | Cost per audio output token |
| output_cost_per_second | Cost per second of audio output |
| output_cost_per_video_per_second | Cost per second of video output |
| output_cost_per_video_per_second_480p | Cost per second of 480p video output |
| output_cost_per_video_per_second_720p | Cost per second of 720p video output |
| output_cost_per_video_per_second_1024p | Cost per second of 1024p video output |
| output_cost_per_video_per_second_1080p | Cost per second of 1080p video output |
| output_cost_per_video_per_second_4k | Cost per second of 4K video output |
| output_cost_per_video_token | Cost per video output token, for providers that meter video in tokens (BytePlus Seedance) |
| input_cost_per_video_per_second_above_128k_tokens | Video input cost above 128k context |
| input_cost_per_audio_per_second_above_128k_tokens | Audio input cost above 128k context |

The resolution-banded video rates are matched on the short edge of the generated video's size, so 1920x1080 and 1080x1920 both resolve to output_cost_per_video_per_second_1080p. A size matching no band falls back to output_cost_per_video_per_second, then output_cost_per_second. The resolved rate is multiplied by the number of clips the job returned. When the provider reports metered video tokens, output_cost_per_video_token applies to them first, and a row without a token rate falls back to the per-second rates.

## Azure Voice Live costs

Azure Voice Live turns use these rates in place of the matching rates above. Each falls back to its normal rate when unset.

| Field | Description |
| - | - |
| input_cost_per_token_voice_live | Cost per text input token |
| output_cost_per_token_voice_live | Cost per text output token |
| cache_read_input_token_cost_voice_live | Cost per cached input token |
| input_cost_per_audio_token_voice_live | Cost per audio input token the model hears natively |
| output_cost_per_audio_token_voice_live | Cost per audio output token from the model's own voice |
| input_cost_per_standard_speech_audio_token_voice_live | Cost per audio input token transcribed by Azure speech to text |
| output_cost_per_standard_speech_audio_token_voice_live | Cost per audio output token from an Azure standard voice |
| input_cost_per_custom_speech_audio_token_voice_live | Cost per audio input token transcribed by a custom speech model |
| output_cost_per_custom_speech_audio_token_voice_live | Cost per audio output token from a custom or personal voice |

## Realtime avatar costs

| Field | Description |
| - | - |
| output_cost_per_avatar_second | Cost per billable second a realtime avatar runs |
| output_cost_per_custom_avatar_second | Cost per billable second a custom avatar runs; falls back to output_cost_per_avatar_second |

Bifrost bills Azure Voice Live avatars. An avatar's time runs from its start (session.updated for WebSocket output, session.avatar.connecting for WebRTC) until the avatar is removed, the session ends, or five minutes after the avatar goes idle, whichever comes first. Speaking and idle time both bill. Each avatar is billed on a log row of its own when it is removed, changes tier, or the session ends, rounded up to the second, under usage.avatar (seconds and tier).
