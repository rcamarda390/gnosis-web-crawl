---
title: "Model Catalog: Usage in Plugins"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/model-catalog.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Model Catalog: Usage in Plugins."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog.md
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog-3.md
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog-5.md
---

# Model Catalog

> Source: https://docs.getbifrost.ai/architecture/framework/model-catalog.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Model Catalog: Usage in Plugins.

## Usage in Plugins

The Model Catalog is designed to be shared across all Bifrost plugins, providing consistent model information and validation logic for governance, load balancing, and other routing mechanisms.

> [!NOTE]
>
> Governance & Load Balancing: Both plugins delegate model validation to the
> Model Catalog's IsModelAllowedForProvider method, ensuring consistent
> handling of cross-provider scenarios and provider-prefixed allowed models. See
> [Provider Routing](by-subject/bifrost/providers/bifrost-providers-provider-routing.md) for configuration examples.

## Initialization

In Bifrost's gateway, the ModelCatalog is initialized once at the start and shared across all plugins:

```go theme={null}
import "github.com/maximhq/bifrost/framework/modelcatalog"

// Initialize model catalog with config store and logger
modelCatalog, err := modelcatalog.Init(context.Background(), &modelcatalog.Config{}, configStore, logger)
if err != nil {
    return fmt.Errorf("failed to initialize model catalog: %w", err)
}
```

## Basic Cost Calculation

Calculate costs from a Bifrost response:

```go theme={null}
// Calculate cost for a completed request
cost := modelCatalog.CalculateCost(
    result, // *schemas.BifrostResponse
    nil,    // *PricingLookupScopes (nil = no scoped overrides)
)

logger.Info("Request cost: $%.6f", cost)
```

## Unified Cost Calculation

CalculateCost is the single entry point for all cost calculations. It handles all request types, semantic cache billing, and tiered pricing automatically:

```go theme={null}
// CalculateCost handles all cost scenarios including cache-aware pricing
cost := modelCatalog.CalculateCost(result, nil) // *schemas.BifrostResponse, *PricingLookupScopes

// Cache hits return 0 for direct hits, embedding cost for semantic matches
// Cache misses return base model cost + embedding generation cost
// Returns 0.0 if pricing data is not found (logs a debug message)
```

## Model Discovery

The ModelCatalog provides several methods to query for model and provider information.

#### Get Models for a Provider

Retrieve a list of all models supported by a specific provider.

```go theme={null}
openaiModels := modelCatalog.GetModelsForProvider(schemas.OpenAI)
for _, model := range openaiModels {
    logger.Info("Found OpenAI model: %s", model)
}
```

Thread-safe: Uses read lock for concurrent access.

#### Get Providers for a Model

Find all providers that offer a specific model, including cross-provider resolution.

```go theme={null}
gpt4Providers := modelCatalog.GetProvidersForModel("gpt-4o")
for _, provider := range gpt4Providers {
    logger.Info("gpt-4o is available from: %s", provider)
}
// Result: [openai, azure, groq] (includes cross-provider mappings)
```

Cross-Provider Resolution:

This method implements intelligent cross-provider routing logic to discover all providers that can serve a model:

1. Direct Match: Checks each provider's model list in modelPool for the exact model name
2. OpenRouter Format: For models found in other providers, checks if provider/model exists in OpenRouter
   * Example: claude-3-5-sonnet found in Anthropic → checks OpenRouter for anthropic/claude-3-5-sonnet
3. Vertex Format: Similar check for Vertex with provider/model format
4. Groq OpenAI Compatibility: For GPT models, checks if openai/model exists in Groq's catalog
5. Bedrock Claude Models: For Claude models, flexible matching against Bedrock's full ARN format

Example:

```go theme={null}
providers := modelCatalog.GetProvidersForModel("claude-3-5-sonnet")
// Returns: [anthropic, vertex, bedrock, openrouter]
// Even though request was just "claude-3-5-sonnet" without provider prefix!
```
