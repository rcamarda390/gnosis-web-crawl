---
title: "Migrating to v2.0.0: JSON field mapping"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v2.0.0: JSON field mapping."
relates_to: ["bifrost-migration-guides-v2-0-0", "bifrost-migration-guides-v2-0-0-5", "bifrost-migration-guides-v2-0-0-7"]
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v2.0.0: JSON field mapping.

## JSON field mapping

| v1.x (`cost`) | 2.0.0 (`cost`) |
| - | - |
| `input_tokens_cost` | `input_cost` (text portion in `input_cost_details.text_cost`) |
| `output_tokens_cost` | `output_cost` (text portion in `output_cost_details.text_cost`) |
| `reasoning_tokens_cost` | `output_cost_details.reasoning_cost` (rolled up in `output_cost`) |
| `citation_tokens_cost` | `output_cost_details.citation_cost` (rolled up in `output_cost`) |
| `search_queries_cost` | `output_cost_details.search_queries_cost` (rolled up in `output_cost`) |
| `request_cost` | `input_cost_details.request_cost` (rolled up in `input_cost`) |
| `total_cost` | `total_cost` (unchanged) |
| (none) | `additional_cost` + `additional_cost_details` (`guardrail_cost`, `mcp_cost`, `semantic_cache_cost`), new in 2.0.0 |

`input_cost_details` also breaks out `audio_cost`, `image_cost`, `cached_read_cost`, and `cached_write_cost`; `output_cost_details` also breaks out `audio_cost` and `image_cost`. Every details field is omitted when zero.

<Note>
  **Reading historical data still works.** `BifrostCost` accepts the legacy flat shape (and a bare float total) when deserializing, so cost objects stored by v1.x, and providers that still emit the flat shape, parse without error. Only newly emitted responses use the nested shape, so update any consumer that reads cost fields by name.
</Note>

**Before** (v1.x response `cost`):

```json theme={null}
{
  "input_tokens_cost": 0.0021,
  "output_tokens_cost": 0.0075,
  "reasoning_tokens_cost": 0.0004,
  "total_cost": 0.0096
}
```

**After** (2.0.0 response `cost`):

```json theme={null}
{
  "input_cost": 0.0021,
  "input_cost_details": { "text_cost": 0.0021 },
  "output_cost": 0.0075,
  "output_cost_details": { "text_cost": 0.0071, "reasoning_cost": 0.0004 },
  "total_cost": 0.0096
}
```

## Go consumers of `schemas.BifrostCost`

The struct fields were renamed to match the JSON above, and the former top-level breakouts now live on the details structs:

**Before:**

```go theme={null}
cost := resp.Cost
input := cost.InputTokensCost
reasoning := cost.ReasoningTokensCost
```

**After:**

```go theme={null}
cost := resp.Cost
input := cost.InputCost
var reasoning float64
if cost.OutputCostDetails != nil {
	reasoning = cost.OutputCostDetails.ReasoningCost
}
```

## Custom log store implementations: `BulkUpdateCost`

`LogStore.BulkUpdateCost` now takes the per-category split instead of a bare total, so a cost recompute keeps the denormalized `input_cost`/`output_cost`/`additional_cost` columns reconciled with the `cost` column.

**Before:**

```go theme={null}
BulkUpdateCost(ctx context.Context, updates map[string]float64) error
```

**After:**

```go theme={null}
BulkUpdateCost(ctx context.Context, updates map[string]CostUpdate) error
```

`CostUpdate` carries `Total`, `Input`, `Output`, and `Additional`. A `BulkUpdateCost` implementation reads these fields and writes them to the row (see `framework/logstore/clickhousestore.go`); it does not construct them. Construction happens in the caller that builds the update map: it turns a `*schemas.BifrostCost` into a `CostUpdate` with `logstore.CostUpdateFromBreakdown(breakdown)` (which attributes an unsplit total to the input side for opaque-total providers), or builds `CostUpdate{Total: t, Input: t}` directly when only a total is available.

***
