---
title: "Load Balance"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/keys-management.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Load Balance."
relates_to:
  - by-subject/bifrost/features/bifrost-features-keys-management-2.md
---

# Load Balance

> Source: https://docs.getbifrost.ai/features/keys-management.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Load Balance.

> Intelligent API key management with weighted load balancing, model-specific filtering, and automatic failover. Distribute traffic across multiple keys for optimal performance and reliability.

## Weighted Load Balancing

Bifrost uses weighted random selection to distribute requests across multiple keys. This allows you to:

Control Traffic Distribution:

* Assign higher weights to premium keys with better rate limits
* Balance between production and backup keys
* Gradually migrate traffic during key rotation

Weight Calculation Example:

```
Key 1: Weight 0.7 (70% probability)
Key 2: Weight 0.3 (30% probability)
Total Weight: 1.0

Random selection ensures statistical distribution over time
```

Algorithm Details:

1. Calculate total weight of all eligible keys
2. Generate random number between 0 and total weight
3. Select key based on cumulative weight ranges
4. A retry after a per-key failure (a rate limit, a rejected credential, an exhausted quota) draws again from the keys not yet tried; a retry after a network error or 5xx reuses the same key. See [How retries work](by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md).

Weight Rules:

* A weight must be a finite number of 0 or more. The API rejects a negative, NaN or infinite weight with 400; such a value in config.json counts as 0.
* A key with weight 0 is not picked while another eligible key has a positive weight. It still serves when it is the only key left, for example on a retry after the others failed.
* When every eligible key has weight 0, keys are picked uniformly at random.

> [!NOTE]
>
> In Bifrost Enterprise, [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md) replaces the static weights with measured ones while key selection is on. Either way, it holds a key the provider refused until one request checks it again (sooner when every key is held), and editing a key releases every hold on it, since the provider's answers applied to the key as it was. See [Held keys](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md).

## Model Whitelisting and Filtering

Keys can be restricted to specific models for access control and cost management:

Model Filtering Logic:

* Empty models array ([]): Denies ALL models (deny-by-default, v1.5.0+) - use ["*"] to allow all
* Populated models array: Key only supports listed models
* blacklisted_models: Optional per-key denylist. If non-empty and the requested model appears in it, the key is excluded-even if that model is also in models (denylist wins over the allowlist)
* regex: entries: In models or blacklisted_models, an entry such as "regex:^gpt-4.*" is an RE2 pattern matched case-insensitively against the whole model name. Other entries stay exact. A pattern that is empty, *, or does not compile is refused with 400
* Model mismatch: Key is excluded from selection for that request

Use Cases:

* Premium Models: Dedicated keys for expensive models (GPT-4, Claude-3)
* Team Separation: Different keys for different teams or projects
* Cost Control: Restrict access to specific model tiers
* Compliance: Separate keys for different security requirements
* Denylist: Block specific models on a key

Example Model Restrictions:

Each key is created individually via POST /api/providers/{provider}/keys:

```json theme={null}
// Premium-only key
{
  "name": "openai-pre-key-1",
  "value": "premium-key",
  "models": ["gpt-4o", "o1-preview"],
  "weight": 1.0
}

// Standard-only key
{
  "name": "openai-std-key-1",
  "value": "standard-key",
  "models": ["gpt-4o-mini", "gpt-3.5-turbo"],
  "weight": 1.0
}

// Shared key with denylist
{
  "name": "openai-shared-key",
  "value": "env.OPENAI_API_KEY",
  "models": ["gpt-4o", "gpt-4o-mini"],
  "blacklisted_models": ["gpt-5"],
  "weight": 1.0
}
```
