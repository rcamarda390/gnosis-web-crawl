---
title: "API Reference: compress() (TypeScript)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use API Reference: compress() (TypeScript)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-3.md
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use API Reference: compress() (TypeScript).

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
  format: { type: "'openai' | 'anthropic' | 'vercel' | 'gemini'", description: 'Format of messages, when known. Skips autodetection, which cannot tell a text-only Vercel AI SDK prompt from OpenAI messages' },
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

## SmartCrusherConfig

<TypeTable type={{
  enabled: { type: 'boolean', description: 'Enable/disable the smart crusher' },
  minItemsToAnalyze: { type: 'number', description: 'Minimum items before analyzing for compression' },
  minTokensToCrush: { type: 'number', description: 'Minimum tokens before applying compression' },
  varianceThreshold: { type: 'number', description: 'Variance threshold for analysis' },
  uniquenessThreshold: { type: 'number', description: 'Uniqueness threshold for deduplication' },
  similarityThreshold: { type: 'number', description: 'Similarity threshold for grouping' },
  maxItemsAfterCrush: { type: 'number', description: 'Maximum items to keep after compression' },
  preserveChangePoints: { type: 'boolean', description: 'Preserve change points in data' },
  useFeedbackHints: { type: 'boolean', description: 'Use feedback hints for scoring' },
  toinConfidenceThreshold: { type: 'number', description: 'TOIN confidence threshold' },
  relevance: { type: 'RelevanceScorerConfig', description: 'Relevance scoring configuration' },
  anchor: { type: 'AnchorConfig', description: 'Anchor selection configuration' },
  dedupIdenticalItems: { type: 'boolean', description: 'Deduplicate identical items' },
  firstFraction: { type: 'number', description: 'Fraction of items to keep from the start' },
  lastFraction: { type: 'number', description: 'Fraction of items to keep from the end' },
}} />
