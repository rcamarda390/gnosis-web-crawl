---
title: "Model Catalog: Error Handling and Fallbacks (cont. 1)"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/model-catalog.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Model Catalog: Error Handling and Fallbacks (cont. 1)."
relates_to: ["bifrost-architecture-framework-model-catalog", "bifrost-architecture-framework-model-catalog-5"]
---

# Model Catalog

> Source: https://docs.getbifrost.ai/architecture/framework/model-catalog.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Model Catalog: Error Handling and Fallbacks (cont. 1).

## Error Handling and Fallbacks (cont. 1)

```go theme={null}
// resolvePricing resolves the pricing entry for a model, trying deployment as fallback.
func (mc *ModelCatalog) resolvePricing(provider, model, deployment string, requestType schemas.RequestType) *configstoreTables.TableModelPricing {
	pricing, exists := mc.getPricing(model, provider, requestType)
	if exists {
		return pricing
	}
	// If pricing not found for model, try the deployment name
	if deployment != "" {
		pricing, exists = mc.getPricing(deployment, provider, requestType)
		if exists {
			return pricing
		}
	}
	return nil
}

// getPricing returns pricing information for a model (thread-safe).
// It implements a multi-step fallback chain:
//   1. Direct lookup by model + provider + mode
//   2. Gemini → Vertex provider fallback
//   3. Vertex "provider/model" prefix stripping
//   4. Bedrock "anthropic." prefix addition for Claude models
//   5. Responses → Chat mode fallback (at each step)
//   6. ImageEdit / ImageVariation → ImageGeneration mode fallback
func (mc *ModelCatalog) getPricing(model, provider string, requestType schemas.RequestType) (*configstoreTables.TableModelPricing, bool) {
	mc.mu.RLock()
	defer mc.mu.RUnlock()

	mode := normalizeRequestType(requestType)

	pricing, ok := mc.pricingData[makeKey(model, provider, mode)]
	if ok {
		return &pricing, true
	}

	// Provider-specific fallbacks (Gemini→Vertex, Vertex prefix strip, Bedrock anthropic. prefix)
	// Each fallback also tries Responses→Chat mode if applicable
	// ...

	// Final fallback: Responses → Chat mode for any provider
	if requestType == schemas.ResponsesRequest || requestType == schemas.ResponsesStreamRequest {
		pricing, ok = mc.pricingData[makeKey(model, provider, normalizeRequestType(schemas.ChatCompletionRequest))]
		if ok {
			return &pricing, true
		}
	}

	return nil, false
}

// When pricing is not found, CalculateCost returns 0.0 and logs a debug message.
// This ensures operations continue smoothly without billing failures.
```

## Cleanup and Lifecycle Management

Properly clean up resources when shutting down:

```go theme={null}
// Cleanup model catalog resources
defer func() {
    if err := modelCatalog.Cleanup(); err != nil {
        logger.Error("Failed to cleanup model catalog: %v", err)
    }
}()
```

## Thread Safety

All `ModelCatalog` operations are thread-safe, making it suitable for concurrent usage across multiple plugins and goroutines. The internal pricing data cache uses read-write mutexes for optimal performance during frequent lookups.

## Best Practices

1. **Shared Instance**: Use a single `ModelCatalog` instance across all plugins to avoid redundant data synchronization.
2. **Error Handling**: Always handle the case where pricing returns 0.0 due to missing model data.
3. **Logging**: Monitor pricing sync failures and missing model warnings in production.
4. **Cache Awareness**: Use `CalculateCost` which automatically handles cache hits/misses and embedding costs.
5. **Resource Cleanup**: Always call `Cleanup()` during application shutdown to prevent resource leaks.

The Model Catalog provides a robust, production-ready foundation for implementing billing, budgeting, and cost monitoring features in Bifrost plugins.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
