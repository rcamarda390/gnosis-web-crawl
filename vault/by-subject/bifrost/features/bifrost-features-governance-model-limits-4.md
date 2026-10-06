---
title: "Model Limits: Virtual key per-provider budget"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/model-limits.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Model Limits: Virtual key per-provider budget."
relates_to: ["bifrost-features-governance-model-limits", "bifrost-features-governance-model-limits-3"]
---

# Model Limits

> Source: https://docs.getbifrost.ai/features/governance/model-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Model Limits: Virtual key per-provider budget.

## Virtual key per-provider budget

Let the staging VK use Anthropic up to \$50/month independently of its OpenAI spend:

```bash theme={null}
curl -X POST "http://localhost:8080/api/governance/model-configs" \
  -H "Content-Type: application/json" \
  -d '{
    "model_name": "*",
    "provider": "anthropic",
    "scope": "virtual_key",
    "scope_id": "vk-staging-team",
    "budgets": [
      { "max_limit": 50.00, "reset_duration": "1M" }
    ]
  }'
```

These VK governance limits are also editable through the **Virtual Keys** page → provider governance section.

***

## Multi-budget daily + monthly cap

Protect against both runaway daily spikes and monthly overruns on a single model:

```bash theme={null}
curl -X POST "http://localhost:8080/api/governance/model-configs" \
  -H "Content-Type: application/json" \
  -d '{
    "model_name": "gpt-4o",
    "provider": "openai",
    "scope": "global",
    "budgets": [
      { "max_limit": 30.00, "reset_duration": "1d" },
      { "max_limit": 500.00, "reset_duration": "1M" }
    ]
  }'
```

All budgets must pass for a request to be allowed — a spike that exhausts the daily cap blocks further requests until it resets, even if the monthly cap has room remaining.

***

## How limits interact

When a request arrives, Bifrost checks every applicable model limit **independently**. All must pass:

```
Request: VK "staging" → openai → gpt-4o

Checks run in order:
  1. Global gpt-4o limit (if any)
  2. Global openai limit (if any)
  3. VK "staging" top-level limit (if any)
  4. VK "staging" → openai limit (if any)
```

If any single limit is exhausted, the request is blocked. Costs are deducted from **all** matching limits after a successful response.

***

## Next Steps

* **[Budget & Limits](./budget-and-limits)** — Budgets at the virtual key, team, and customer hierarchy level
* **[Virtual Keys](./virtual-keys)** — Create and manage virtual keys with provider configs
* **[Routing](./routing)** — Automatic failover when a limit is exhausted

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
