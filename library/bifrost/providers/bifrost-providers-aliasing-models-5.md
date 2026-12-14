---
title: "Aliasing Models: Multi-step rewrites with chaining"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/aliasing-models.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Aliasing Models: Multi-step rewrites with chaining."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-aliasing-models.md
  - by-subject/bifrost/providers/bifrost-providers-aliasing-models-4.md
  - by-subject/bifrost/providers/bifrost-providers-aliasing-models-6.md
---

# Aliasing Models

> Source: https://docs.getbifrost.ai/providers/aliasing-models.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Aliasing Models: Multi-step rewrites with chaining.

## Multi-step rewrites with chaining

Setting chain_rule: true on a rule causes Bifrost to re-evaluate the full scope chain with the new provider/model as the new context. This lets you build layered alias resolution where a global rule establishes provider intent and a VK-scoped rule applies the final key selection.

Scenario: All clients send model: "best-model". Premium VKs should get gpt-5 via a high-tier key; standard VKs should get gpt-4.1 via a lower-tier key.

Rule 1 - Global scope (chain_rule: true):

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

This establishes that best-model resolves to OpenAI and re-evaluates the scope chain with provider="openai", model="best-model".

Rule 2a - VK scope on premium-vk (chain_rule: false):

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

Rule 2b - VK scope on standard-vk (chain_rule: false):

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

What happens for a premium-vk request:

```
model="best-model" via premium-vk
  ↓ Rule 1 (global, chain_rule: true)
provider="openai", model="best-model" - re-evaluate scope chain
  ↓ Rule 2a (premium-vk scope, chain_rule: false)
provider="openai", model="gpt-5" - done
OpenAI receives model="gpt-5"
```

What happens for a standard-vk request:

## Multi-step rewrites with chaining (cont. 1)

```
model="best-model" via standard-vk
  ↓ Rule 1 (global, chain_rule: true)
provider="openai", model="best-model" - re-evaluate scope chain
  ↓ Rule 2b (standard-vk scope, chain_rule: false)
provider="openai", model="gpt-4.1" - done
OpenAI receives model="gpt-4.1"
```

Each step in the chain can change provider, model, or both. Cycle detection prevents infinite loops.

See the [Routing Rules](by-subject/bifrost/providers/bifrost-providers-routing-rules.md) documentation for the full CEL expression reference, priority configuration, and chaining details.

## Advanced: Combining Both Layers

Static and dynamic aliasing compose naturally - routing rules fire first (at the HTTP layer), then key-level aliases resolve second (inside the inference worker, after key selection). This lets you separate concerns across two distinct layers:

* Routing rules decide *which provider* and *which key tier* to use, based on who is making the request
* Key aliases handle *the final model identifier* forwarded to the provider
