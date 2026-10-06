---
title: "Load Balance"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/keys-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Load Balance."
relates_to: ["bifrost-features-keys-management-2"]
---

# Load Balance

> Source: https://docs.getbifrost.ai/features/keys-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Load Balance.

> Intelligent API key management with weighted load balancing, model-specific filtering, and automatic failover. Distribute traffic across multiple keys for optimal performance and reliability.

## Weighted Load Balancing

Bifrost uses weighted random selection to distribute requests across multiple keys. This allows you to:

**Control Traffic Distribution:**

* Assign higher weights to premium keys with better rate limits
* Balance between production and backup keys
* Gradually migrate traffic during key rotation

**Weight Calculation Example:**

```
Key 1: Weight 0.7 (70% probability)
Key 2: Weight 0.3 (30% probability)
Total Weight: 1.0

Random selection ensures statistical distribution over time
```

**Algorithm Details:**

1. Calculate total weight of all eligible keys
2. Generate random number between 0 and total weight
3. Select key based on cumulative weight ranges
4. If selected key fails, automatic fallback to next available key

## Model Whitelisting and Filtering

Keys can be restricted to specific models for access control and cost management:

**Model Filtering Logic:**

* **Empty `models` array (`[]`)**: Denies ALL models (deny-by-default, v1.5.0+) - use `["*"]` to allow all
* **Populated `models` array**: Key only supports listed models
* **`blacklisted_models`**: Optional per-key denylist. If non-empty and the requested model appears in it, the key is excluded-even if that model is also in `models` (denylist wins over the allowlist)
* **`regex:` entries**: In `models` or `blacklisted_models`, an entry such as `"regex:^gpt-4.*"` is an RE2 pattern matched case-insensitively against the whole model name. Other entries stay exact. A pattern that is empty, `*`, or does not compile is refused with 400
* **Model mismatch**: Key is excluded from selection for that request

**Use Cases:**

* **Premium Models**: Dedicated keys for expensive models (GPT-4, Claude-3)
* **Team Separation**: Different keys for different teams or projects
* **Cost Control**: Restrict access to specific model tiers
* **Compliance**: Separate keys for different security requirements
* **Denylist**: Block specific models on a key

**Example Model Restrictions:**

Each key is created individually via `POST /api/providers/{provider}/keys`:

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

## Deployment Mapping (Azure & Bedrock)

For cloud providers with deployment-based routing, Bifrost validates deployment availability:

**Azure:**

* Keys must have deployment mappings for specific models
* Deployment name maps to actual Azure deployment identifier
* Missing deployment excludes key from selection

**AWS Bedrock:**

* Supports model profiles and direct model access
* Deployment mappings enable inference profile routing
* ARN configuration determines URL formation

**Deployment Validation Process:**

1. Check if provider uses deployments (Azure/Bedrock)
2. Verify deployment exists for requested model
3. Exclude keys without proper deployment mapping
4. Continue with standard weighted selection
