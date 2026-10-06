---
title: "SmartCrusher"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/smart-crusher.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use SmartCrusher."
relates_to: ["headroom-docs-content-docs-smart-crusher-2"]
---

# SmartCrusher

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/smart-crusher.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use SmartCrusher.

SmartCrusher is Headroom's compressor for JSON tool outputs. This is the compressor that fires automatically when ContentRouter detects JSON arrays.

<Callout type="info" title="Lossless-first, not keep/drop-first">
  By default SmartCrusher tries a **lossless** compaction first: if the array is cleanly tabular (a consistent set of keys across items), it re-encodes every item into a compact `csv-schema` form and keeps it *if that saves at least 30% of the bytes* -- no items are dropped, they're just represented more compactly. Only when that lossless fold doesn't clear the 30% bar (or the array isn't cleanly tabular) does SmartCrusher fall back to the scored keep/drop behavior described below. See `headroom/transforms/smart_crusher.py:415-419`. Set `with_compaction=False` on `SmartCrusher(...)` to force the pre-lossless keep/drop-only path (this is also what Headroom's retention-property tests use).
</Callout>

## How It Works

When the lossy keep/drop path runs, SmartCrusher doesn't blindly truncate arrays -- it scores each item across five dimensions:

1. **First/Last items** -- Context for pagination and recency
2. **Error items** -- 100% preservation of error states (never dropped)
3. **Anomalies** -- Statistical outliers (> 2 standard deviations from the mean)
4. **Relevant items** -- Matches to the user's query via BM25/embeddings
5. **Change points** -- Significant transitions in data

On that path, the target size is `max_items_after_crush` (15 by default): a 1,000-item array becomes ~15 items with all the information the LLM actually needs (measured: a 1,000-item array with `with_compaction=False` compressed to 16 items).

## What Gets Preserved

| Category | Preserved | Why |
|---|---|---|
| Errors | 100% | Critical for debugging |
| First N | 100% | Context and pagination |
| Last N | 100% | Recency |
| Anomalies | All | Unusual values matter |
| Relevant | Top K | Match user's query |
| Others | Sampled | Statistical representation |

## Quick Start

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
```ts twoslash
import { compress } from "headroom-ai";

// SmartCrusher fires automatically for JSON tool outputs
const messages = [
  { role: "system" as const, content: "You are a helpful assistant." },
  { role: "user" as const, content: "Find errors in the last 24 hours" },
  {
    role: "tool" as const,
    content: JSON.stringify({ results: new Array(1000).fill({ status: "ok" }) }),
    tool_call_id: "call_1",
  },
];

const result = await compress(messages);
console.log(`Tokens saved: ${result.tokensSaved}`);
// SmartCrusher keeps errors, anomalies, and relevant items
```
</Tab>
<Tab value="Python">
```python
import json
from headroom import SmartCrusher

crusher = SmartCrusher()

# crush() takes a JSON string, not a dict
tool_output = json.dumps({"results": ["...1000 items..."]})

# Returns a CrushResult; the compressed JSON string is `.compressed`
result = crusher.crush(tool_output, query="user's question")
print(result.compressed)
print(result.strategy)  # e.g. "lossless:table(...)" or "smart_sample(1000->15)"
```
</Tab>
</Tabs>

## Configuration

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
```ts twoslash
import { compress } from "headroom-ai";

// Configure via the Headroom proxy or HeadroomClient
const result = await compress(messages, {
  model: "gpt-4o",
  tokenBudget: 10000, // SmartCrusher will reduce JSON to fit
});

console.log(`Transforms: ${result.transformsApplied}`);
// ["smart_crusher", "cache_aligner"]
```
</Tab>
<Tab value="Python">
```python
from headroom import SmartCrusher, SmartCrusherConfig

config = SmartCrusherConfig(
    min_tokens_to_crush=200,      # Only compress if > 200 tokens
    max_items_after_crush=15,     # Keep at most 15 items (lossy path only)
    first_fraction=0.3,           # Keep first 30% of items
    last_fraction=0.15,           # Keep last 15% of items
    variance_threshold=2.0,       # Statistical variance threshold
    preserve_change_points=True,  # Keep significant transitions
)

crusher = SmartCrusher(config)
result = crusher.crush(tool_output, query="find payment failures")
```
</Tab>
</Tabs>
