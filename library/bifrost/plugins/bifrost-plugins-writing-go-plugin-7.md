---
title: "Writing Go Plugins: Understanding Each Function (cont. 2)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 2)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-6.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-8.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 2).

## Understanding Each Function (cont. 2)

```go theme={null}
func (p *MyPlugin) PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
	cost := ctx.CalculateCost(resp) // compute synchronously
	go func() {
		p.reportToBilling(cost) // then use the value anywhere
	}()
	return resp, bifrostErr, nil
}
```

Prefer this over doing arithmetic on GetModelInfo(...).Pricing. That field carries only flat prompt and completion rates, while CalculateCost applies the full pricing resolution:

* Long-context tiers (128k / 200k / 272k)
* Batch, priority, flex and fast rates
* Cache read and cache write costs
* The provider and request-mode fallback chain, so aliased and provider-prefixed models still resolve
* Any virtual key, user, or provider key pricing override in effect for this request

> [!WARNING]
>
> Call ctx.CalculateCost synchronously inside your hook. It reads governance scopes (user ID, virtual key ID, selected key ID) off the request context, and that read is not safe once the request has been cancelled. If you need the cost in a background goroutine, compute it in the hook and close over the float64 as shown above.

Returns 0 when no catalog is configured or the response carries no billable usage.

#### ctx.CalculateCostBreakdown(resp) <sup>v1.10.2+</sup>

Returns the same cost as CalculateCost, split by category. Use it when your plugin bills, meters or reports input, output, cache read and cache write separately rather than as one number.

## Understanding Each Function (cont. 3)

```go theme={null}
func (p *MyPlugin) PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
	cost := ctx.CalculateCostBreakdown(resp) // compute synchronously
	if cost == nil {
		return resp, bifrostErr, nil // nothing billable, or no catalog configured
	}
	go func() {
		p.reportToBilling(cost.TotalCost)
		if cost.InputCostDetails != nil {
			p.reportCacheSavings(cost.InputCostDetails.CachedReadCost, cost.InputCostDetails.CachedWriteCost)
		}
	}()
	return resp, bifrostErr, nil
}
```

What comes back - a *schemas.BifrostCost, shaped like the token usage it prices. For costs calculated from the catalog, InputCost + OutputCost + AdditionalCost == TotalCost, and each side's details sum to that side. When a provider reports its own cost (for example xAI's cost_in_usd_ticks), the object may carry only TotalCost:

| Field | Type | Description |
| - | - | - |
| TotalCost | float64 | Identical to ctx.CalculateCost(resp) for the same response |
| InputCost | float64 | Prompt side |
| InputCostDetails | *schemas.InputCostDetails | TextCost, AudioCost, ImageCost, CachedReadCost, CachedWriteCost, RequestCost (flat per-request surcharge) |
| OutputCost | float64 | Completion side |
| OutputCostDetails | *schemas.OutputCostDetails | TextCost, AudioCost, ImageCost, ReasoningCost, CitationCost, SearchQueriesCost |
| AdditionalCost | float64 | Internal sidecar calls with no token category |
| AdditionalCostDetails | *schemas.AdditionalCostDetails | GuardrailCost, MCPCost, SemanticCacheCost, RoutingCost |

Key points:
