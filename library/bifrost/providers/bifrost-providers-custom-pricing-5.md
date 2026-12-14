---
title: "Custom Pricing: Token costs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Token costs."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-4.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-6.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Token costs.

## Token costs

| Field | Description |
| - | - |
| input_cost_per_token | Standard input token cost |
| output_cost_per_token | Standard output token cost |
| input_cost_per_token_batches | Input token cost for batch requests |
| output_cost_per_token_batches | Output token cost for batch requests |
| input_cost_per_token_priority | Input token cost for priority requests |
| output_cost_per_token_priority | Output token cost for priority requests |
| input_cost_per_token_ultrafast | Input token cost for ultrafast requests |
| output_cost_per_token_ultrafast | Output token cost for ultrafast requests |
| input_cost_per_token_flex | Input token cost for flex requests |
| output_cost_per_token_flex | Output token cost for flex requests |
| input_cost_per_token_decisions | Input token cost for decision requests, flat across the context window (no tiering). Always wins over input_cost_per_token, whether it comes from the datasheet or an override; input_cost_per_token is only the fallback when no decision rate is set. Cached decision tokens are priced at cache_read_input_token_cost and cache_creation_input_token_cost, flat beside a decision rate, or at the decision rate when the row has no cache rate |
| output_cost_per_token_decisions | Output token cost for decision requests, flat across the context window (no tiering). Always wins over output_cost_per_token, whether it comes from the datasheet or an override; output_cost_per_token is only the fallback when no decision rate is set |
| input_cost_per_token_fast | Input token cost for fast-mode requests (flat across the full context window - no tiering) |
| output_cost_per_token_fast | Output token cost for fast-mode requests (flat across the full context window - no tiering) |
| input_cost_per_character | Input cost per character (character-billed models) |

## Token tier costs

| Field | Description |
| - | - |
| input_cost_per_token_above_128k_tokens | Input cost above 128k context |
| output_cost_per_token_above_128k_tokens | Output cost above 128k context |
| input_cost_per_token_above_100k_tokens | Input cost above 100k context |
| output_cost_per_token_above_100k_tokens | Output cost above 100k context |
| input_cost_per_token_above_200k_tokens | Input cost above 200k context |
| input_cost_per_token_above_200k_tokens_priority | Input cost above 200k context for priority requests |
| output_cost_per_token_above_200k_tokens | Output cost above 200k context |
| output_cost_per_token_above_200k_tokens_priority | Output cost above 200k context for priority requests |
| input_cost_per_token_above_272k_tokens | Input cost above 272k context |
| input_cost_per_token_above_272k_tokens_priority | Input cost above 272k context for priority requests |
| input_cost_per_token_flex_above_272k_tokens | Input cost above 272k context for flex requests |
| output_cost_per_token_above_272k_tokens | Output cost above 272k context |
| output_cost_per_token_above_272k_tokens_priority | Output cost above 272k context for priority requests |
| output_cost_per_token_flex_above_272k_tokens | Output cost above 272k context for flex requests |
| input_cost_per_token_above_272k_tokens_ultrafast | Input cost above 272k context for ultrafast requests |
| output_cost_per_token_above_272k_tokens_ultrafast | Output cost above 272k context for ultrafast requests |
| input_cost_per_image_above_128k_tokens | Input cost per image above 128k context |
