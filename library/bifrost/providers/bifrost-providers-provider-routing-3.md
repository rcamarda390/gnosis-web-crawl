---
title: "Provider Routing: Syncing Behavior"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Syncing Behavior."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-2.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-4.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Syncing Behavior.

## Syncing Behavior

> [accordion] Initial Sync (Startup)
>
> When Bifrost starts, it performs a complete model catalog initialization:
>
> Step-by-step process (from server.go:Bootstrap()):
>
> 1. Load Pricing Data
>
> ```go theme={null}
> // 1. Download from URL
> pricingData := loadPricingFromURL(ctx)
>
> // 2. Store in database (if configStore available)
> configStore.CreateModelPrices(ctx, pricingData)
>
> // 3. Load into memory cache
> mc.pricingData = map[string]TableModelPricing{...}
> ```
>
> 2. Populate Initial Model Pool
>
> ```go theme={null}
> // Build modelPool from pricing data
> mc.populateModelPoolFromPricingData()
> // Result: modelPool[provider] = [models from pricing]
> ```
>
> 3. Fetch Dynamic Models
>
> ```go theme={null}
> // Call ListAllModels for all configured providers
> modelData, err := client.ListAllModels(ctx, nil)
>
> // Add results to model pool
> mc.AddModelDataToPool(modelData)
> // Result: modelPool enriched with provider-specific models
> ```
>
> 4. Handle Failures Gracefully
>
> If list models API fails for a provider:
>
> ```json theme={null}
> {"level":"warn","message":"failed to list models for provider ollama: connection refused"}
> ```
>
> * Logged as warning, does not stop startup
> * Provider remains usable with models from pricing data
> * Can be manually refreshed later via API
>
> Result: Bifrost is ready with a comprehensive model catalog combining both sources.

## Syncing Behavior (cont. 1)

> [accordion] Ongoing Sync (Background)
>
> While Bifrost is running, the catalog stays up-to-date through background workers:
>
> Pricing Data Sync:
>
> * Background worker runs every 1 hour (ticker interval)
> * Checks if 24 hours have elapsed since last sync (configurable)
> * If yes, downloads fresh pricing data and updates database + memory cache
> * Timer resets after successful sync
>
> List Models API Sync:
> Triggered by these events:
>
> 1. Provider Added: When a new provider is configured
>    ```bash theme={null}
>    POST /api/v1/providers
>    # Automatically calls ListModels for the new provider
>    ```
>
> 2. Provider Updated: When provider config changes (keys, endpoints, etc.)
>    ```bash theme={null}
>    PUT /api/v1/providers/{provider}
>    # Refetches models to detect changes
>    ```
>
> 3. Manual Refresh: Via API endpoint
>    ```bash theme={null}
>    POST /api/v1/providers/{provider}/models/refetch
>    # Explicitly refetches models for a provider
>    ```
>
> 4. Manual Delete + Refetch: Clear and reload models
>    ```bash theme={null}
>    DELETE /api/v1/providers/{provider}/models
>    POST /api/v1/providers/{provider}/models/refetch
>    # Useful when models are out of sync
>    ```
>
> Failure Handling:
>
> * Pricing URL fails but database has data → Use cached database records
> * Pricing URL fails and no database data → Error logged, existing memory cache retained
> * List models API fails → Log warning, retain existing model pool entries

## Syncing Behavior (cont. 2)

> [accordion] Fallback Strategy
>
> Bifrost's multi-layered approach ensures high availability:
>
> Layer 1: Pricing Data Persistence
>
> ```
> URL fails → Database → Memory cache → Continue operation
> ```
>
> Layer 2: Model Pool Redundancy
>
> ```
> ListModels fails → Pricing data models → Continue with reduced catalog
> ```
>
> Layer 3: Runtime Validation
>
> ```
> Model not in catalog → Special cross-provider rules → May still work
> ```
>
> Example Scenario:
>
> ```
> Situation:
> - Pricing URL is down
> - OpenAI ListModels API is down
> - User requests gpt-4o on OpenAI
>
> Bifrost's Response:
> 1. ✅ Pricing data available from database (last sync 12h ago)
> 2. ✅ Model pool has gpt-4o from previous ListModels call
> 3. ✅ Request proceeds normally
> 4. 📊 Cost calculated from cached pricing data
> ```
>
> This design ensures requests never fail due to sync issues as long as one data source is available.
