---
title: "MiniMax"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/minimax.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MiniMax."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-minimax-2.md
---

# MiniMax

> Source: https://docs.getbifrost.ai/providers/supported-providers/minimax.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MiniMax.

> MiniMax conversion guide for chat, streaming, tool calling, reasoning, image generation with image-01, H3 video generation, text-to-speech and speech-to-text

## Overview

MiniMax is an OpenAI-compatible provider with its own Bifrost implementation. Chat goes through the shared OpenAI converters. Image and video generation use MiniMax's native endpoints, which Bifrost maps to the standard image and video APIs. Key characteristics:

* OpenAI-compatible chat. Chat Completions use /v1/chat/completions.
* Reasoning. Bifrost asks MiniMax to split thinking into reasoning_content, so it never shows up as <think> tags inside the answer.
* Tool calling. Function tools use the OpenAI-compatible schema.
* Vision. MiniMax-M3 and MiniMax-M3.1-Flash-Preview accept image_url parts. The M2.x models are text only.
* Responses API. Converted to Chat Completions internally.
* Image generation. image-01 through /v1/image_generation.
* Video generation. MiniMax-H3 and MiniMax-H3-Max as async tasks through /v2/video_generation.
* Text-to-speech. speech-2.8-hd, speech-2.8-turbo and older speech models through /v1/t2a_v2, streamed or not.
* Speech-to-text. asr-1.0 through /v1/speech_to_text, with sentence or word timestamps, speaker labels, SRT/VTT output and streaming.

### Supported operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/chat/completions |
| Responses API | ✅ | ✅ | /v1/chat/completions |
| List Models | ✅ | - | /v1/models |
| Image Generation | ✅ | ❌ | /v1/image_generation |
| Video Generation | ✅ | - | /v2/video_generation |
| Video Retrieve | ✅ | - | /v2/query/video_generation/{task_id} |
| Video Download | ✅ | - | signed URL from the task |
| Video Delete | ✅ | - | DELETE /v2/video_generation/{task_id} |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |
| Speech (TTS) | ✅ | ✅ | /v1/t2a_v2 |
| Transcriptions (STT) | ✅ | ✅ | /v1/speech_to_text |
| Image Edit | ❌ | ❌ | - |
| Video List | ❌ | - | - |
| Files, Batch | ❌ | ❌ | - |

## Setup and configuration

Bifrost calls https://api.minimax.io by default. Both pay-as-you-go API keys and M Plan subscription keys work, since MiniMax sends both as a bearer token. For the mainland China platform, set network_config.base_url to https://api.minimaxi.com.

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers. Look for MiniMax under Configured Providers. If it is missing, click Add New Provider and select MiniMax.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.MINIMAX_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific models this key should serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "minimax": {
>       "keys": [
>         {
>           "name": "minimax-key-1",
>           "value": "env.MINIMAX_API_KEY",
>           "models": [
>             "*"
>           ],
>           "weight": 1.0
>         }
>       ]
>     }
>   }
> }
> ```

> [tab] API
>
> Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md).

> [tab] Go SDK
>
> ```go theme={null}
> case schemas.MiniMax:
> return []schemas.Key{{
>         Name:   "minimax-key-1",
>         Value:  *schemas.NewSecretVar("env.MINIMAX_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

## 1. Chat Completions
