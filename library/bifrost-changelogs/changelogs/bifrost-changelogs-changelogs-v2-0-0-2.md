---
title: "v2.0.0: ✨ Features (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: ✨ Features (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-3.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: ✨ Features (cont. 1).

## ✨ Features (cont. 1)

* Bifrost Overhead Latency - upstream_latency and overhead_latency are recorded on every log, aggregated (avg, p90, p95, p99) in the dashboard's new Bifrost Overhead chart and shown in the log detail view; the overhead is decomposed by span self-time into serialization, conversion, plugins, middleware, key selection, queue wait, networking, client delivery and scheduling buckets (including streaming per-chunk parse, conversion and backpressure and the worker hand-off), persisted to overhead_breakdown and rendered as a stacked bar in the log detail view; a bifrost_overhead_latency_microseconds histogram is exported to Prometheus and OpenTelemetry and upstream_latency_ms/overhead_latency_ms tags to Maxim, while breakdown spans are kept out of observability connectors
* Notification Center - Role-targeted dashboard notifications stored in the database, delivered over WebSocket and surfaced in a topbar tray via GET/POST /api/notifications
* Topbar and Responsive Dashboard - Persistent topbar with page titles, theme toggle, external links, user menu and version; responsive layouts across all views with truncation and tooltips for long values and icon-only buttons; version-skew detection with an auto-reloading upgrading screen
* Video Edits - POST /v1/videos/edits applies prompt-driven edits, upscaling and background removal to an existing video supplied as bytes, a URL or a provider video ID, on OpenAI and Runware
* Runware Chat, Catalog and Media Operations - Chat completions, streaming and Responses via Runware's OpenAI-compatible endpoint, ListModels from the curated catalog, image upscale via /v1/images/edits (type=upscale), image-to-3D and async 3D generation via /v1/videos (type=3d), provider-reported per-task cost, and a raw /runware_passthrough route
* JSON Image Edits - POST /v1/images/edits accepts JSON bodies with URL or base64 images and typed extra params in addition to multipart

## ✨ Features (cont. 2)

* OpenAI Ultrafast Service Tier - service_tier: "ultrafast" is forwarded only to models that support it and billed at dedicated ultrafast rates, with matching custom pricing override fields
* Service Tier on Logs - Logs record the tier actually served, including Anthropic's service_tier from message_start on streams, with a Service Tier column and detail field so repricing uses the served tier
* Pricing Fields - New per-request flat fee (cost_per_request), megapixel-based image tiers (4/8/16/32/64 MP), per-size and joint size+quality image rates for gpt-image-1-style models, and input_cost_per_query for rerank flow through datasheet sync, the cost engine, custom overrides, the API and the UI override form; upscale output resolution is backfilled from target/factor on Replicate so tiered rates bill the real output size
* Model Catalog Pricing and Overrides - Pricing data in the model catalog (thanks [@johnbrett](https://github.com/johnbrett)!), with resolved pricing overrides exposed on /api/models/details and on catalog rows, shown in the dashboard
* Typed Embeddings on Bedrock - Titan V2 embeddingTypes and Cohere embedding_types on Converse, the native invoke route and LangChain BedrockEmbeddings
* Rerank Upgrades - Structured JSON documents, return_documents, next_token pagination, caller document IDs preserved in every result, Cohere-shaped errors, cross-provider responses converted back to the caller's wire shape, and /genai/v1/rank served cross-provider
* OpenRouter Speech, Transcription and Embeddings - TTS and STT through OpenRouter's audio endpoints, and embedding models included in ListModels
* Grok on Bedrock Mantle - xai. models route through the openai/v1 Mantle path
* Gemini 3 Thinking Levels - A per-model thinkingLevel support table clamps requested levels to the rungs each model implements; reasoning_effort: "none" sets the model's floor level instead of zeroing thinkingBudget
