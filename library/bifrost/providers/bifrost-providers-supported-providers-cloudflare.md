---
title: "Cloudflare"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cloudflare.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cloudflare."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cloudflare-2.md
---

# Cloudflare

> Source: https://docs.getbifrost.ai/providers/supported-providers/cloudflare.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cloudflare.

> Cloudflare Workers AI conversion guide - OpenAI-compatible chat, streaming, Responses, embeddings, model listing, and native Clef decisions

## Overview

Cloudflare Workers AI is a built-in Bifrost provider (cloudflare). Use it for:

* Chat and Responses with Workers AI text models, streaming included
* Embeddings, including as the embedding provider for [semantic caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md)
* Decisions with Cloudflare's Clef models (clef, clef-flash, clef-omni), including image inputs

Each key carries its own Cloudflare account ID, so one provider can serve several accounts.

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /accounts/{account_id}/ai/v1/chat/completions |
| Responses API | ✅ | ✅ | /accounts/{account_id}/ai/v1/chat/completions |
| Embeddings | ✅ | - | /accounts/{account_id}/ai/v1/embeddings |
| Decisions | ✅ | - | /accounts/{account_id}/ai/run/@cf/cloudflare/{model} |
| List Models | ✅ | - | /accounts/{account_id}/ai/models/search |
| Image Generation | Not yet | Not yet | - |
| Speech (TTS) | Not yet | Not yet | - |
| Transcriptions (STT) | Not yet | Not yet | - |
| Rerank | Not yet | - | - |
| Text Completions | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

> [!NOTE]
>
> Not supported yet: Workers AI hosts image generation, text-to-speech, speech recognition, and reranking models, but Bifrost does not route these operations to Cloudflare yet. Until it does, they return UnsupportedOperationError, like the other operations marked ❌ (Text Completions, Video, Files, Batch, Containers, OCR, Count Tokens, and Passthrough).

## Setup & Configuration

You need a Cloudflare API token with Workers AI permission and your Cloudflare account ID. Each request goes to the account of the key that serves it.

> [tab] Web UI
>
> Cloudflare key with an API token, allowed models, and the Account ID field
>
> 1. Navigate to Models > Model Providers. Click Add New Provider and select Cloudflare.
> 2. Click Add Key.
> 3. Set a name for the key.
> 4. Paste your API token, or use an environment variable such as env.CLOUDFLARE_API_TOKEN.
> 5. Set Account ID (Required), for example env.CLOUDFLARE_ACCOUNT_ID.
> 6. Set Allowed Models to All Models (default) or a specific allowlist.
> 7. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "cloudflare": {
>       "keys": [
>         {
>           "name": "cloudflare-key-1",
>           "value": "env.CLOUDFLARE_API_TOKEN",
>           "models": ["*"],
>           "weight": 1.0,
>           "cloudflare_key_config": {
>             "account_id": "env.CLOUDFLARE_ACCOUNT_ID"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | cloudflare_key_config.account_id | string | Yes | Cloudflare account ID that serves Workers AI. Supports the env. prefix |

> [tab] API
>
> Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md). Include cloudflare_key_config.account_id in the key body.

> [tab] Go SDK
>
> ```go theme={null}
> case schemas.Cloudflare:
> return []schemas.Key{{
>         Name:   "cloudflare-key-1",
>         Value:  *schemas.NewSecretVar("env.CLOUDFLARE_API_TOKEN"),
>         Models: []string{"*"},
>         Weight: 1.0,
>         CloudflareKeyConfig: &schemas.CloudflareKeyConfig{
>             AccountID: *schemas.NewSecretVar("env.CLOUDFLARE_ACCOUNT_ID"),
>         },
>     }}, nil
> ```

## Setup & Configuration (cont. 1)

A key without an account ID fails with no account ID configured: set cloudflare_key_config.account_id on the key.
