---
title: "Model Catalog: **4. Intelligent Cache Cost Handling**"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/model-catalog.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Model Catalog: **4. Intelligent Cache Cost Handling**."
relates_to: ["bifrost-architecture-framework-model-catalog", "bifrost-architecture-framework-model-catalog-3"]
---

# Model Catalog

> Source: https://docs.getbifrost.ai/architecture/framework/model-catalog.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Model Catalog: **4. Intelligent Cache Cost Handling**.

## **4. Intelligent Cache Cost Handling**

It integrates with semantic caching to provide accurate cost calculations:

* **Cache Hits**: Zero cost for direct cache hits, and embedding cost only for semantic matches.
* **Cache Misses**: Combined cost of the base model usage plus the embedding generation cost for cache storage.

## **5. Tiered Pricing Support**

The system automatically applies different pricing rates for high-token contexts, reflecting real provider pricing models. Two tiers are supported: above 128k tokens and above 200k tokens, with the higher tier taking precedence when both are configured.

## **6. Time-of-Day Pricing**

Models can declare recurring weekly peak windows (`peak_hours`) and a discount (`off_peak_cost_multiplier`) that scales every usage-based charge outside them — DeepSeek's V4 lineup, for instance, bills at half rate outside Monday-Friday `01:00-04:00` and `06:00-10:00` UTC.

The mechanism is generic: nothing in the cost engine names a provider, so any model whose datasheet row carries the two fields is priced this way. Base rates are the peak prices and the multiplier only ever scales downward, so a row with an incomplete or unparseable schedule bills at the full rate rather than under-billing. Flat per-request and per-query fees are excluded from the discount.

Peak vs off-peak is decided by the request's **start time**, carried on `LookupScopes.BilledAt`, so pricing is deterministic and a stream crossing a boundary bills entirely at its start-time rate.

## Configuration

The `ModelCatalog` can be configured during initialization by passing a `Config` struct.

```go theme={null}
type Config struct {
	PricingURL          *string        `json:"pricing_url,omitempty"`
	PricingSyncInterval *time.Duration `json:"pricing_sync_interval,omitempty"`
}
```

* **`PricingURL`**: Overrides the default URL (`https://getbifrost.ai/datasheet`) for downloading the pricing sheet.
* **`PricingSyncInterval`**: Customizes the interval for periodic pricing data synchronization. The default is 24 hours.

This configuration is passed during the initialization of the `ModelCatalog`:

```go theme={null}
config := &modelcatalog.Config{
    PricingURL: "https://my-custom-url.com/pricing.json",
}
modelCatalog, err := modelcatalog.Init(context.Background(), config, configStore, logger)
```

## ModelCatalog

The `ModelCatalog` is the central component that handles all model and pricing operations:

```go theme={null}
type ModelCatalog struct {
    configStore configstore.ConfigStore
    logger      schemas.Logger

    pricingURL          string
    pricingSyncInterval time.Duration

    // In-memory cache for fast access
    pricingData map[string]configstoreTables.TableModelPricing
    mu          sync.RWMutex

    modelPool map[schemas.ModelProvider][]string

    // Background sync worker
    syncTicker *time.Ticker
    done       chan struct{}
    wg         sync.WaitGroup
    syncCtx    context.Context
    syncCancel context.CancelFunc
}
```

## Pricing Data Structure

Each model's pricing information includes comprehensive cost metrics, supporting various modalities and tiered pricing:
