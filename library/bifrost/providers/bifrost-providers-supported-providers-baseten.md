---
title: "Baseten"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/baseten.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Baseten."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten-2.md
---

# Baseten

> Source: https://docs.getbifrost.ai/providers/supported-providers/baseten.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Baseten.

> Baseten guide for Model APIs chat, streaming, tool calling, reasoning, the Responses API and decision models, plus dedicated deployments for chat, embeddings, transcription and image generation

## Overview

Baseten serves open models two ways, and the Bifrost baseten provider covers both:

* Model APIs. A shared, OpenAI-compatible endpoint at https://inference.baseten.co/v1 for models such as zai-org/GLM-5.3, deepseek-ai/DeepSeek-V4-Pro-0813 and openai/gpt-oss-120b. Bifrost uses it by default.
* Dedicated deployments. A model you deployed yourself, with its own URL such as https://model-<id>.api.baseten.co/environments/production/sync/v1. You point a model alias at it with deployment_url.

Both take your Baseten API key as a bearer token.

### Supported operations

| Operation | Model APIs | Dedicated deployment | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /chat/completions |
| Chat Completions (stream) | ✅ | ✅ | /chat/completions |
| Responses API | ✅ | ✅ (through chat) | /responses (Model APIs), /chat/completions (deployments) |
| Responses API (stream) | ✅ | ✅ (through chat) | /responses (Model APIs), /chat/completions (deployments) |
| Embeddings | ❌ | ✅ | /embeddings |
| Transcriptions (STT) | ❌ | ✅ | /audio/transcriptions |
| Rerank | ❌ | ✅ | /sync/rerank |
| Image Generation | ❌ | ✅ | /images/generations, or the deployment's /predict |
| Decisions | ✅ | ❌ | /systemone |
| List Models | ✅ | - | /models |
| Text Completions | ❌ | ❌ | - |
| Speech (TTS), Image Edit, Image Variation, Image streaming, Video | ❌ | ❌ | - |
| Files, Batch, Count Tokens | ❌ | ❌ | - |

Model APIs has no embeddings, rerank, audio or image routes, so those operations need a dedicated deployment. A request without one fails with an error that names the missing deployment_url. Baseten's TTS and classification deployments, and rerankers served on /predict, use their own request shapes, which Bifrost doesn't translate. FLUX.1 image Trusses are the exception: see image generation. Baseten has no video generation models.

## Setup and configuration

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers. If Baseten isn't under Configured Providers, click Add New Provider and select Baseten.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your Baseten API key directly or use an environment variable (for example, env.BASETEN_API_KEY).
> 5. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "baseten": {
>       "keys": [
>         {
>           "name": "baseten-key-1",
>           "value": "env.BASETEN_API_KEY",
>           "models": ["*"],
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
> case schemas.Baseten:
> return []schemas.Key{{
>         Name:   "baseten-key-1",
>         Value:  *schemas.NewSecretVar("env.BASETEN_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

network_config.base_url changes the Model APIs host. Leave it empty to use https://inference.baseten.co/v1.
