---
title: "API Reference: chat.completions.simulate()"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use API Reference: chat.completions.simulate()."
relates_to: ["headroom-docs-content-docs-api-reference", "headroom-docs-content-docs-api-reference-3"]
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use API Reference: chat.completions.simulate().

## chat.completions.simulate()

Preview optimization without making an API call.

```python
plan = client.chat.completions.simulate(
    model="gpt-4o",
    messages=[...],
)

print(f"Tokens: {plan.tokens_before} -> {plan.tokens_after}")
print(f"Savings: {plan.tokens_saved/plan.tokens_before*100:.1f}%")
print(f"Transforms: {plan.transforms}")
```

**Returns:** `SimulationResult`

## compress() (TypeScript)

Top-level function to compress messages via the Headroom proxy.

<TypeTable type={{
  model: { type: 'string', description: 'Model name for token counting and context limits' },
  baseUrl: { type: 'string', description: 'Base URL for the Headroom proxy' },
  apiKey: { type: 'string', description: 'API key for authentication' },
  timeout: { type: 'number', description: 'Request timeout in milliseconds' },
  fallback: { type: 'boolean', description: 'Return original messages on failure instead of throwing' },
  retries: { type: 'number', description: 'Number of retry attempts on failure' },
  client: { type: 'HeadroomClientInterface', description: 'Pre-configured client instance to use' },
  tokenBudget: { type: 'number', description: 'Token budget — compress to fit within this limit' },
  hooks: { type: 'CompressionHooks', description: 'Compression hooks for pre/post processing' },
}} />

```ts twoslash
import { compress } from 'headroom-ai';

const result = await compress(messages, {
  model: 'gpt-4o',
  baseUrl: 'http://localhost:8787',
  timeout: 15_000,
  fallback: true,
  retries: 2,
  tokenBudget: 100_000,
});
```

## get_stats()

Quick stats for the current session (no database query).

```python
stats = client.get_stats()
# Returns dict with "session", "config", and "transforms" keys
```

## get_metrics()

Query stored metrics from the database.

```python
from datetime import datetime, timedelta

metrics = client.get_metrics(
    start_time=datetime.utcnow() - timedelta(hours=1),
    limit=100,
)
```

## get_summary()

Aggregate statistics across all stored metrics.

```python
summary = client.get_summary()
# Returns dict with total_requests, total_tokens_before, total_tokens_after,
# total_tokens_saved, avg_tokens_saved, avg_cache_alignment,
# audit_count, optimize_count
```

## validate_setup()

Validate that the client is configured correctly.

```python
result = client.validate_setup()
# Returns {"valid": bool, "provider": {...}, "storage": {...},
#          "config": {...}, "cache_optimizer": {...}}, each with "ok"/"error"
if not result["valid"]:
    for key in ("provider", "storage", "config", "cache_optimizer"):
        if not result[key]["ok"]:
            print(f"  - {key}: {result[key]['error']}")
```

---
