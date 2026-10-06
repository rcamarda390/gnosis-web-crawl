---
title: "Governance: Model Limits"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Governance: Model Limits."
relates_to: ["bifrost-deployment-guides-config-json-governance", "bifrost-deployment-guides-config-json-governance-2", "bifrost-deployment-guides-config-json-governance-4"]
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Governance: Model Limits.

## Model Limits

`governance.model_configs` applies budgets and rate limits keyed on a model name, an optional provider, and a scope. This is the same data the **Budget & Limits → Model Limits** UI manages.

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
| `id` | Yes | Unique identifier |
| `model_name` | Yes | Model name, or `"*"` to match all models |
| `provider` | No | Provider name; omit to apply across all providers |
| `scope` | No | `"global"` (default, all traffic) or `"virtual_key"` (one VK) |
| `scope_id` | Conditional | Required when `scope` is `"virtual_key"` — the virtual key `id` |
| `budget_id` | No | References a `governance.budgets` entry |
| `rate_limit_id` | No | References a `governance.rate_limits` entry |

***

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
| `id` | Yes | Unique rule ID |
| `name` | Yes | Human-readable name |
| `cel_expression` | No | CEL expression. `"true"` matches every request |
| `targets` | Yes | Weighted target list (weights must sum to `1.0`) |
| `enabled` | No | Default `true` |
| `priority` | No | Evaluation order within scope - lower numbers run first |
| `scope` | No | `"global"` (default), `"team"`, `"customer"`, `"virtual_key"` |
| `scope_id` | Conditional | Required when `scope` is not `"global"` |
| `chain_rule` | No | If `true`, re-evaluates the chain after this rule matches |
| `fallbacks` | No | Ordered fallback list if the primary target fails. See [Fallback Fields](#fallback-fields) |

## Target Fields

| Field | Required | Description |
| - | - | - |
| `weight` | Yes | Fraction of traffic (all weights in a rule must sum to `1.0`) |
| `provider` | No | Target provider. Omit to keep the incoming request's provider |
| `model` | No | Target model. Omit to keep the incoming request's model |
| `provider_key_name` | No | Pin a specific provider key by name. Requires `provider`, and is resolved to an internal key ID at load time |

## Fallback Fields

Each entry is either the string `"provider/model"` (use `"provider/"` to keep the incoming model), or an object when it needs to pin a key:

| Field | Required | Description |
| - | - | - |
| `provider` | Yes | Fallback provider |
| `model` | No | Fallback model. Omit to keep the incoming request's model |
| `provider_key_name` | No | Pin a specific provider key by name, resolved to an internal key ID at load time. Omit for load-balanced key selection |

```json theme={null}
"fallbacks": [
  "anthropic/claude-sonnet-4-5",
  { "provider": "vertex", "provider_key_name": "vertex-prod" }
]
```

A fallback whose pinned key is missing from that provider's pool is skipped, and the chain moves to the next entry.

***
