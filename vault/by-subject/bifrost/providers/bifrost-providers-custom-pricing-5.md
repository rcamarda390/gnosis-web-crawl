---
title: "Custom Pricing: Creating an override (cont. 3)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Pricing: Creating an override (cont. 3)."
relates_to: ["bifrost-providers-custom-pricing", "bifrost-providers-custom-pricing-4", "bifrost-providers-custom-pricing-6"]
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Pricing: Creating an override (cont. 3).

## Creating an override (cont. 3)

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `id` | string | Yes | Unique override ID (UUID recommended) |
    | `name` | string | Yes | Human-readable label |
    | `scope_kind` | string | Yes | One of: `global`, `provider`, `provider_key`, `user`, `user_provider`, `user_provider_key`, `virtual_key`, `virtual_key_provider`, `virtual_key_provider_key` |
    | `user_id` | string | Conditional | Required for `user*` scopes |
    | `virtual_key_id` | string | Conditional | Required for `virtual_key*` scopes |
    | `provider_id` | string | Conditional | Required for `provider`, `virtual_key_provider`, and `user_provider` scopes |
    | `provider_key_id` | string | Conditional | Required for `provider_key`, `virtual_key_provider_key`, and `user_provider_key` scopes |
    | `match_type` | string | Yes | `exact` or `wildcard` |
    | `pattern` | string | Yes | Model name or wildcard prefix ending with `*` |
    | `request_types` | array | Yes | Request types this override applies to. At least one value required. |
    | `pricing_patch` | string | No | JSON-encoded pricing fields to override |
    | `config_hash` | string | No | Auto-managed. Do not set manually |
  </Tab>
</Tabs>

***

## Pricing fields reference

Any field you set (including `0`) is applied as an override; omitted fields are left unchanged. Cost fields are per unit in USD, except `cost_per_request`, which is a flat fee applied once per billed request; multiplier fields are dimensionless.

## Token costs

| Field | Description |
| - | - |
| `input_cost_per_token` | Standard input token cost |
| `output_cost_per_token` | Standard output token cost |
| `input_cost_per_token_batches` | Input token cost for batch requests |
| `output_cost_per_token_batches` | Output token cost for batch requests |
| `input_cost_per_token_priority` | Input token cost for priority requests |
| `output_cost_per_token_priority` | Output token cost for priority requests |
| `input_cost_per_token_ultrafast` | Input token cost for ultrafast requests |
| `output_cost_per_token_ultrafast` | Output token cost for ultrafast requests |
| `input_cost_per_token_flex` | Input token cost for flex requests |
| `output_cost_per_token_flex` | Output token cost for flex requests |
| `input_cost_per_token_fast` | Input token cost for fast-mode requests (flat across the full context window - no tiering) |
| `output_cost_per_token_fast` | Output token cost for fast-mode requests (flat across the full context window - no tiering) |
| `input_cost_per_character` | Input cost per character (character-billed models) |

## Token tier costs

| Field | Description |
| - | - |
| `input_cost_per_token_above_128k_tokens` | Input cost above 128k context |
| `output_cost_per_token_above_128k_tokens` | Output cost above 128k context |
| `input_cost_per_token_above_200k_tokens` | Input cost above 200k context |
| `input_cost_per_token_above_200k_tokens_priority` | Input cost above 200k context for priority requests |
| `output_cost_per_token_above_200k_tokens` | Output cost above 200k context |
| `output_cost_per_token_above_200k_tokens_priority` | Output cost above 200k context for priority requests |
| `input_cost_per_token_above_272k_tokens` | Input cost above 272k context |
| `input_cost_per_token_above_272k_tokens_priority` | Input cost above 272k context for priority requests |
| `input_cost_per_token_flex_above_272k_tokens` | Input cost above 272k context for flex requests |
| `output_cost_per_token_above_272k_tokens` | Output cost above 272k context |
| `output_cost_per_token_above_272k_tokens_priority` | Output cost above 272k context for priority requests |
| `output_cost_per_token_flex_above_272k_tokens` | Output cost above 272k context for flex requests |
| `input_cost_per_token_above_272k_tokens_ultrafast` | Input cost above 272k context for ultrafast requests |
| `output_cost_per_token_above_272k_tokens_ultrafast` | Output cost above 272k context for ultrafast requests |
| `input_cost_per_image_above_128k_tokens` | Input cost per image above 128k context |
