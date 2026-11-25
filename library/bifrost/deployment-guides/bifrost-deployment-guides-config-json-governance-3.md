---
title: "Governance: Rate Limits"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Governance: Rate Limits."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance-4.md
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Governance: Rate Limits.

## Rate Limits

Rate limits cap requests or tokens over a rolling window:

```json theme={null}
{
  "governance": {
    "rate_limits": [
      {
        "id": "rl-platform-hourly",
        "request_max_limit": 1000,
        "request_reset_duration": "1h",
        "token_max_limit": 1000000,
        "token_reset_duration": "1h"
      }
    ]
  }
}
```

| Field | Required | Description |
| - | - | - |
| id | Yes | Unique rate limit ID |
| request_max_limit | No | Maximum requests in window |
| request_reset_duration | No | Window for request counter |
| token_max_limit | No | Maximum tokens (input + output) in window |
| token_reset_duration | No | Window for token counter |

Attach a rate limit to a virtual key via virtual_keys[].rate_limit_id, or to a provider config via virtual_keys[].provider_configs[].rate_limit_id.

## Model Limits

governance.model_configs applies budgets and rate limits keyed on a model name, an optional provider, and a scope. This is the same data the Budget & Limits → Model Limits UI manages.

```json theme={null}
{
  "governance": {
    "model_configs": [
      {
        "id": "mc-gpt4o-global",
        "model_name": "gpt-4o",
        "provider": "openai",
        "budget_id": "budget-production",
        "rate_limit_id": "rl-platform-hourly"
      },
      {
        "id": "mc-openai-provider",
        "model_name": "*",
        "provider": "openai",
        "scope": "global",
        "budget_id": "budget-production"
      },
      {
        "id": "mc-vk-dev-toplevel",
        "model_name": "*",
        "scope": "virtual_key",
        "scope_id": "vk-dev-all",
        "budget_id": "budget-dev"
      }
    ]
  }
}
```

| Field | Required | Description |
| - | - | - |
| id | Yes | Unique identifier |
| model_name | Yes | Model name, or "*" to match all models |
| provider | No | Provider name; omit to apply across all providers |
| scope | No | "global" (default, all traffic) or "virtual_key" (one VK) |
| scope_id | Conditional | Required when scope is "virtual_key" — the virtual key id |
| budget_id | No | References a governance.budgets entry |
| rate_limit_id | No | References a governance.rate_limits entry |

## Routing Rules

Routing rules dynamically select the provider and model for each request based on a [CEL](https://cel.dev) expression. They are evaluated in priority order before the request is dispatched.

```json theme={null}
{
  "governance": {
    "routing_rules": [
      {
        "id": "route-gpt4-to-azure",
        "name": "Redirect GPT-4o to Azure",
        "cel_expression": "request.model == 'gpt-4o'",
        "targets": [
          { "provider": "azure", "model": "gpt-4o", "weight": 1.0 }
        ]
      },
      {
        "id": "route-cost-split",
        "name": "Split traffic 70/30 between providers",
        "cel_expression": "true",
        "targets": [
          { "provider": "openai",    "weight": 0.7 },
          { "provider": "anthropic", "weight": 0.3 }
        ]
      }
    ]
  }
}
```

## Rule Fields

| Field | Required | Description |
| - | - | - |
| id | No | Unique rule ID. Omit it to match the rule by name, scope and scope_id instead. See Matching rules across restarts |
| name | Yes | Human-readable name |
| cel_expression | No | CEL expression. "true" matches every request |
| targets | Yes | Weighted target list (weights must sum to 1.0) |
| enabled | No | Default true |
| priority | No | Evaluation order within scope - lower numbers run first |
| scope | No | "global" (default), "team", "customer", "virtual_key" |
| scope_id | Conditional | Required when scope is not "global" |
| chain_rule | No | If true, re-evaluates the chain after this rule matches |
| fallbacks | No | Ordered fallback list if the primary target fails. See Fallback Fields |
| ttft_timeout_ms | No | Time-to-first-token (TTFT) cutoff for streaming requests, 1 to 300000 ms. An attempt with no first token in time is cut off and the next fallback runs; the last attempt is never cut off. See [TTFT cutoff](https://docs.getbifrost.ai/providers/routing-rules.md#time-to-first-token-ttft-cutoff) |
