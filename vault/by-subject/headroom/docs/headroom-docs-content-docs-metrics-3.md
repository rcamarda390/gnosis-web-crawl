---
title: "Metrics & Monitoring: Compression Result Metrics"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/metrics.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Metrics & Monitoring: Compression Result Metrics."
relates_to: ["headroom-docs-content-docs-metrics", "headroom-docs-content-docs-metrics-2", "headroom-docs-content-docs-metrics-4"]
---

# Metrics & Monitoring

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/metrics.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Metrics & Monitoring: Compression Result Metrics.

## Compression Result Metrics

Every `compress()` call returns metrics:

```ts twoslash
import { compress } from 'headroom-ai';

const result = await compress(messages, { model: 'gpt-4o' });
console.log(`Tokens: ${result.tokensBefore} -> ${result.tokensAfter}`);
console.log(`Saved: ${result.tokensSaved} (${(result.compressionRatio * 100).toFixed(1)}%)`);
console.log(`Transforms: ${result.transformsApplied.join(', ')}`);
```

</Tab>
<Tab value="Python">

## Session Stats

Quick stats for the current session (no database query):

```python
stats = client.get_stats()
print(f"Mode: {stats['config']['mode']}")
print(f"Tokens saved: {stats['session']['tokens_saved_total']}")
print(f"Requests optimized: {stats['session']['requests_optimized']}")
```

Returns:

```python
{
    "session": {
        "requests_total": 10,
        "requests_optimized": 8,
        "requests_audit": 2,
        "tokens_saved_total": 15000,
        "cache_hits": 3,
    },
    "config": {
        "mode": "optimize",
        "provider": "openai",
        "cache_optimizer": "openai-prefix-stabilizer",
        "semantic_cache": False,
    },
    "transforms": {
        "smart_crusher_enabled": True,
        "cache_aligner_enabled": True,
    },
}
```

## Historical Metrics

Query stored metrics from the database:

```python
from datetime import datetime, timedelta

metrics = client.get_metrics(
    start_time=datetime.utcnow() - timedelta(hours=1),
    limit=100,
)

for m in metrics:
    print(f"{m.timestamp}: {m.tokens_input_before} -> {m.tokens_input_after}")
```

## Summary Statistics

Aggregate statistics across all stored metrics:

```python
summary = client.get_summary()
print(f"Total requests: {summary['total_requests']}")
print(f"Total tokens saved: {summary['total_tokens_saved']}")
print(f"Avg tokens saved per request: {summary['avg_tokens_saved']:.0f}")
```

</Tab>
</Tabs>

## Logging

<Tabs groupId="lang" items={['Python', 'Proxy']}>
<Tab value="Python">
```python
import logging

# INFO level shows compression summaries
logging.basicConfig(level=logging.INFO)

# DEBUG level shows detailed transform decisions
logging.basicConfig(level=logging.DEBUG)
```

Example output:

```
INFO:headroom.transforms.pipeline:Pipeline complete: 45000 -> 4500 tokens (saved 40500, 90.0% reduction)
INFO:headroom.transforms.smart_crusher:SmartCrusher applied top_n strategy: kept 15 of 1000 items
DEBUG:headroom.transforms.smart_crusher:Kept items: [0,1,2,42,77,97,98,99] (errors at 42, warnings at 77)
```
</Tab>
<Tab value="Proxy">
```bash
# Log to file
headroom proxy --log-file headroom.jsonl

# Increase verbosity (no --log-level flag; use the env var)
HEADROOM_LOG_LEVEL=debug headroom proxy
```
</Tab>
</Tabs>
