---
title: "Provider Routing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-2.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing.

> Understand how Bifrost routes requests across AI providers using governance rules and adaptive load balancing.

## Overview

Bifrost offers two powerful methods for routing requests across AI providers, each serving different use cases:

1. Governance-based Routing: Explicit, user-defined routing rules configured via Virtual Keys
2. Adaptive Load Balancing: Automatic, performance-based routing powered by real-time metrics (Enterprise feature)

When both methods are available, governance takes precedence because users have explicitly defined their routing preferences through provider configurations on Virtual Keys.

> [!NOTE]
>
> When to use which method:
>
> * Use Governance when you need explicit control, compliance requirements, or specific cost optimization strategies
> * Use Adaptive Load Balancing for automatic performance optimization and minimal configuration overhead

## The Model Catalog

The Model Catalog is Bifrost's central registry that tracks which models are available from which providers. It powers both governance-based routing and adaptive load balancing by maintaining an up-to-date mapping of models to providers.

> [!NOTE]
>
> Architecture Documentation: For detailed technical documentation on the
> Model Catalog implementation, including API reference, thread safety, and
> advanced usage patterns, see [Model Catalog
> Architecture](https://docs.getbifrost.ai/architecture/framework/model-catalog.md).

## Data Sources

The Model Catalog combines two data sources to maintain a comprehensive and up-to-date model registry:

1. Pricing Data (Primary source)
   * Downloaded from a remote URL (configurable, defaults to https://getbifrost.ai/datasheet)
   * Contains model names, pricing tiers, and provider mappings
   * Synced to database on startup and refreshed periodically (default: every 24 hours)
   * Used for cost calculation and initial model-to-provider mapping
   * Stored as: In-memory map pricingData[model|provider|mode] for O(1) lookups

2. Provider List Models API (Secondary source)
   * Calls each provider's /v1/models endpoint during startup
   * Enriches the catalog with provider-specific models and aliases
   * Re-fetched when providers are added/updated via API or dashboard
   * Adds models that may not be in pricing data yet (e.g., newly released models)
   * Stored as: In-memory map modelPool[provider][]models

> [!NOTE]
>
> Why two sources? Pricing data provides comprehensive model coverage with
> cost information, while the List Models API ensures you can use newly released
> models immediately without waiting for pricing data updates.

## How Model Availability is Determined

Bifrost uses a sophisticated multi-step process to determine if a model is available for a provider:

> [accordion] GetModelsForProvider(provider)
>
> Purpose: Find all models available for a specific provider
>
> Lookup Process:
>
> 1. Check modelPool[provider] for direct matches
> 2. Return all models in that provider's slice
>
> Example:
>
> ```go theme={null}
> models := GetModelsForProvider("openai")
> // Returns: ["gpt-4o", "gpt-4o-mini", "gpt-4-turbo", "gpt-3.5-turbo", ...]
> ```
>
> Used by:
>
> * Routing Methods to validate allowed_models
> * Dashboard model selector dropdowns
> * API responses for /v1/models?provider=openai
