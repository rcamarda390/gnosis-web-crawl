---
title: "Aliasing Models: Dynamic Aliasing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/aliasing-models.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Aliasing Models: Dynamic Aliasing."
relates_to: ["bifrost-providers-aliasing-models", "bifrost-providers-aliasing-models-2", "bifrost-providers-aliasing-models-4"]
---

# Aliasing Models

> Source: https://docs.getbifrost.ai/providers/aliasing-models.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Aliasing Models: Dynamic Aliasing.

## Dynamic Aliasing

Dynamic aliasing uses [Routing Rules](/providers/routing-rules) to rewrite the model at request time based on a CEL expression. Unlike static aliases (which are fixed to a key), dynamic aliases fire conditionally and are scoped - so the same model name can resolve differently depending on who is making the request.

## How scopes make it dynamic

Routing rules are organized into four scopes, evaluated in priority order:

```
Virtual Key scope  →  Team scope  →  Customer scope  →  Global scope
```

This means you can configure aliasing at any level of your org hierarchy. For example:

* **Global scope** aliases `"best-model"` → `"gpt-4o-mini"` (cost-effective default for everyone)
* **Team scope** for the AI team overrides `"best-model"` → `"claude-3-5-sonnet-20241022"` (more capable)
* **Virtual Key scope** for a specific VK overrides `"best-model"` → `"o1"` (highest capability, specific use case)

Each requester gets the right model behind the same name, with zero changes to the application.

## Example: alias based on request type

```json theme={null}
{
  "name": "route-embeddings-to-fast-model",
  "cel_expression": "request_type == 'embedding' && model == 'embedder'",
  "targets": [
    { "model": "text-embedding-3-small", "weight": 1.0 }
  ],
  "scope": "global"
}
```

Any request with `model: "embedder"` that is an embedding request gets routed to `"text-embedding-3-small"`.

## Example: alias with provider switch

```json theme={null}
{
  "name": "premium-tier-routing",
  "cel_expression": "headers['x-tier'] == 'premium'",
  "targets": [
    { "provider": "anthropic", "model": "claude-3-5-sonnet-20241022", "weight": 1.0 }
  ],
  "scope": "global"
}
```

Premium-tier requests get routed to Anthropic's Sonnet regardless of what model the client sent.

## Multi-step rewrites with chaining

Setting `chain_rule: true` on a rule causes Bifrost to re-evaluate the full scope chain with the new provider/model as the new context. This lets you build layered alias resolution where a global rule establishes provider intent and a VK-scoped rule applies the final key selection.

**Scenario:** All clients send `model: "best-model"`. Premium VKs should get `gpt-5` via a high-tier key; standard VKs should get `gpt-4.1` via a lower-tier key.

**Rule 1 - Global scope (`chain_rule: true`):**

```json theme={null}
{
  "name": "resolve-best-model-provider",
  "cel_expression": "model == 'best-model'",
  "targets": [
    { "provider": "openai", "model": "best-model", "weight": 1.0 }
  ],
  "scope": "global",
  "chain_rule": true
}
```

This establishes that `best-model` resolves to OpenAI and re-evaluates the scope chain with `provider="openai", model="best-model"`.

**Rule 2a - VK scope on `premium-vk` (`chain_rule: false`):**

```json theme={null}
{
  "name": "premium-model-selection",
  "cel_expression": "provider == 'openai' && model == 'best-model'",
  "targets": [
    { "provider": "openai", "model": "gpt-5", "weight": 1.0 }
  ],
  "scope": "virtual_key",
  "scope_id": "premium-vk"
}
```

**Rule 2b - VK scope on `standard-vk` (`chain_rule: false`):**

```json theme={null}
{
  "name": "standard-model-selection",
  "cel_expression": "provider == 'openai' && model == 'best-model'",
  "targets": [
    { "provider": "openai", "model": "gpt-4.1", "weight": 1.0 }
  ],
  "scope": "virtual_key",
  "scope_id": "standard-vk"
}
```

**What happens for a `premium-vk` request:**

```
model="best-model" via premium-vk
  ↓ Rule 1 (global, chain_rule: true)
provider="openai", model="best-model" - re-evaluate scope chain
  ↓ Rule 2a (premium-vk scope, chain_rule: false)
provider="openai", model="gpt-5" - done
OpenAI receives model="gpt-5"
```

**What happens for a `standard-vk` request:**
