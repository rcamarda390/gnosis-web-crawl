---
title: "Vertex AI: Anthropic Models (Claude)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: Anthropic Models (Claude)."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-7", "bifrost-providers-supported-providers-vertex-9"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: Anthropic Models (Claude).

## Anthropic Models (Claude)

When using Anthropic models through Vertex AI, Bifrost converts requests to Anthropic's message format.

### Parameter Mapping for Anthropic

All Anthropic-standard parameters are supported:

* **Reasoning/Thinking**: `reasoning` parameters converted to `thinking` structure
* **System messages**: Extracted and placed in separate `system` field
* **Tool message grouping**: Consecutive tool messages merged
* **API version**: Automatically set to `vertex-2023-10-16` for Anthropic models

Refer to [Anthropic documentation](/providers/supported-providers/anthropic) for detailed conversion details.

### Special Notes for Vertex + Anthropic

* Responses API uses special `/v1/messages` endpoint
* `anthropic_version` automatically set to `vertex-2023-10-16`
* Minimum reasoning budget: 1024 tokens
* Model field removed from request (Vertex uses different identification)
* `prompt_cache.auto_inject` applies to **Claude models only**. Vertex serves Claude and
  Gemini side by side, and only Claude takes a per-block cache marker; Gemini caches
  through a `cachedContent` resource instead, so injection is a no-op there. See
  [Prompt caching](/features/prompt-caching).

## Region Selection

The region determines the API endpoint:

| Region | Endpoint | Purpose |
| - | - | - |
| `us-central1` | `us-central1-aiplatform.googleapis.com` | US Central |
| `us-west1` | `us-west1-aiplatform.googleapis.com` | US West |
| `eu-west1` | `eu-west1-aiplatform.googleapis.com` | Europe West |
| `global` | `aiplatform.googleapis.com` | Global (no region prefix) |

Availability varies by region. Check [GCP documentation](https://cloud.google.com/vertex-ai/docs/general/locations) for model availability.

### Multi-region-only models

Some models (e.g. Claude Opus 4.7/4.8) are published only on Google's multi-region pool endpoints. When such a model is requested with a single US or Europe region, Bifrost automatically promotes the call to the matching pool endpoint (`aiplatform.us.rep.googleapis.com` / `aiplatform.eu.rep.googleapis.com`) and rewrites the `locations/` path segment to `us` / `eu`. Set `force_single_region: true` on the Vertex key (or per-deployment) to disable this and keep the exact region you configured — for example when you serve these models from a single region via provisioned throughput. Endpoint rewrites are emitted at `debug` log level.

## Streaming

Streaming format depends on model type:

* **Gemini models**: Standard Gemini streaming with server-sent events
* **Anthropic models**: Anthropic message streaming format

***

## 2. Responses API

The Responses API is available for both Anthropic (Claude) and Gemini models on Vertex AI.
