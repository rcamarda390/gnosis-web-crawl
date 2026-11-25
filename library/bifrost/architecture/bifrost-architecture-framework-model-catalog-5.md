---
title: "Model Catalog: Model Discovery (cont. 1)"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/model-catalog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Model Catalog: Model Discovery (cont. 1)."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog.md
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog-4.md
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog-6.md
---

# Model Catalog

> Source: https://docs.getbifrost.ai/architecture/framework/model-catalog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model Catalog: Model Discovery (cont. 1).

## Model Discovery (cont. 1)

> [!NOTE]
>
> This cross-provider logic powers Bifrost's intelligent routing capabilities.
> See [Provider Routing](https://docs.getbifrost.ai/providers/provider-routing.md#the-model-catalog) for
> detailed examples of how this enables features like weighted routing via proxy
> providers.

#### Check Model Allowance for Provider

Validate if a model is allowed for a specific provider based on an allowed models list. This method is used internally by governance and load balancing plugins.

```go theme={null}
// ["*"] wildcard - uses catalog to determine support
isAllowed := modelCatalog.IsModelAllowedForProvider(
    schemas.OpenRouter,
    "gpt-4o",
    schemas.WhiteList{"*"}, // wildcard = check catalog
)
// Returns: true (catalog knows OpenRouter supports openai/gpt-4o)

// Explicit allowedModels with provider prefix
isAllowed := modelCatalog.IsModelAllowedForProvider(
    schemas.OpenRouter,
    "gpt-4o",
    schemas.WhiteList{"openai/gpt-4o", "anthropic/claude-3-5-sonnet"},
)
// Returns: true (strips "openai/" prefix and matches "gpt-4o")

// Explicit allowedModels without prefix
isAllowed := modelCatalog.IsModelAllowedForProvider(
    schemas.OpenAI,
    "gpt-4o",
    schemas.WhiteList{"gpt-4o", "gpt-4o-mini"},
)
// Returns: true (direct match)
```

Behavior:

* ["*"] wildcard: Delegates to GetProvidersForModel (includes cross-provider logic) - this is the "allow all via catalog" mode
* Non-empty explicit list: Checks for both direct matches and provider-prefixed entries
* Empty slice ([]string{} / empty schemas.WhiteList): Returns false (deny-all) - mirrors the config deny-by-default semantics

> [!NOTE]
>
> In config.json and the governance API, allowed_models: [] (empty array)
> means deny all models (deny-by-default, v1.5.0+). The Go helper
> IsModelAllowedForProvider behaves the same way: an empty allowedModels
> slice also returns false. Use ["*"] to allow all models validated through
> the catalog.

## Model Discovery (cont. 2)

* Direct: "gpt-4o" matches "gpt-4o"
* Prefixed: "openai/gpt-4o" matches request for "gpt-4o" (prefix stripped)

Use Cases:

* Governance Routing: Validate if a model request is allowed for a provider configuration
* Load Balancing: Filter providers based on allowed models before performance scoring
* Virtual Key Validation: Check if a model can be used with a specific virtual key's provider configs

> [!TIP]
>
> This method is the central validation point for both governance and load
> balancing plugins, ensuring consistent model allowance logic across all
> routing mechanisms. It handles all edge cases including proxy providers
> (OpenRouter, Vertex) and provider-prefixed model entries.

#### Dynamically Add Models

You can dynamically add models to the catalog's pool from a v1/models compatible response structure. This is useful for providers that expose a model list endpoint.

```go theme={null}
// response is *schemas.BifrostListModelsResponse
modelCatalog.AddModelDataToPool(response)
```

This is automatically done in Bifrost gateway initialization for all providers that are supported by Bifrost.

When to use:

* After fetching models from a provider's /v1/models endpoint
* When a new provider is dynamically added at runtime
* For testing with custom model lists

## Reloading Configuration

You can reload the pricing configuration at runtime if you need to change the pricing URL or sync interval.

```go theme={null}
newConfig := &modelcatalog.Config{
    PricingSyncInterval: 12 * time.Hour,
}
err := modelCatalog.UpdateSyncConfig(ctx, newConfig)
```

## Error Handling and Fallbacks

The Model Catalog handles missing pricing data gracefully with intelligent fallbacks:
