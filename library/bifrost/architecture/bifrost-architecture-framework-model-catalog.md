---
title: "Model Catalog"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/model-catalog.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Model Catalog."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog-2.md
---

# Model Catalog

> Source: https://docs.getbifrost.ai/architecture/framework/model-catalog.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Model Catalog.

> A centralized system for managing model information, pricing, and capabilities across all supported AI providers.

The Model Catalog is a foundational component of Bifrost that provides a unified interface for managing AI models, including their pricing, capabilities, and availability. It serves as a centralized repository for all model-related information, enabling dynamic cost calculation, intelligent model routing, and efficient resource management.

> [!NOTE]
>
> Related Documentation: The Model Catalog powers Bifrost's intelligent
> routing system. See [Provider Routing](by-subject/bifrost/providers/bifrost-providers-provider-routing.md) for
> detailed examples of how governance and load balancing use the catalog to make
> routing decisions, including cross-provider scenarios and weighted routing via
> proxy providers.

## Core Features

> [!NOTE]
>
> The megapixel image rates, along with input_cost_per_query and cost_per_request,
> are available in Bifrost v2.0.0 and above.

## 1. Automatic Pricing Synchronization

The Model Catalog manages pricing data through a two-phase approach:

Startup Behavior:

* With ConfigStore: Downloads a pricing sheet from Maxim's datasheet, persists it to the config store, and then loads it into memory for fast lookups.
* Without ConfigStore: Downloads the pricing sheet directly into memory on every startup.

Ongoing Synchronization:

* When ConfigStore is available, an automatic sync occurs every 24 hours to keep pricing data current.
* All pricing data is cached in memory for O(1) lookup performance during cost calculations.

This ensures that cost calculations always use the latest pricing information from AI providers while maintaining optimal performance.

## 2. Multi-Modal Cost Calculation

It supports diverse pricing models across different AI operation types:

* Text Operations: Token-based pricing for chat completions, text completions, responses, and embeddings. Cache-read/cache-write pricing applies to chat/text/responses when providers surface prompt cache token details.
* Audio Processing: Character-based, token-based, and duration-based pricing for speech synthesis and transcription, with audio token detail breakdown. Speech responses populate usage.input_chars so speech can be billed by input characters in addition to tokens/duration.
* Image Processing: Per-image (input_cost_per_image/output_cost_per_image), per-pixel (input_cost_per_pixel/output_cost_per_pixel), or token-based pricing with text/image token breakdown.
* Video Processing: Token-based or duration-based pricing. Input can use prompt tokens or input_cost_per_video_per_second; output can use completion tokens or fall back to a resolution-banded per-second rate (output_cost_per_video_per_second_480p / _720p / _1024p / _1080p / _4k, matched on the short edge of the video's size), then output_cost_per_video_per_second / output_cost_per_second. The per-second rate is multiplied by the number of clips returned.
* Reranking: Input/output token pricing with search query cost support.
* Prompt Caching: Separate rates for cache-read tokens (cached_read_tokens) and cache-creation tokens (cached_write_tokens), both surfaced under prompt_tokens_details (see Prompt Cache Cost Calculation).

## 3. Model Information Management

The Model Catalog maintains a pool of available models for each provider, populated from both pricing data and provider list models APIs. This enables:

* Model Discovery: Listing all available models for a given provider
* Provider Discovery: Finding all providers that support a specific model with intelligent cross-provider resolution (OpenRouter, Vertex, Groq, Bedrock)
* Model Validation: Checking if a model is allowed for a provider based on allowed models lists (supports provider-prefixed entries)

## 4. Intelligent Cache Cost Handling

It integrates with semantic caching to provide accurate cost calculations:

* Cache Hits: Zero cost for direct cache hits, and embedding cost only for semantic matches.
* Cache Misses: Combined cost of the base model usage plus the embedding generation cost for cache storage.
