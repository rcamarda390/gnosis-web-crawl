---
title: "SmartCrusher: Configuration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/smart-crusher.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use SmartCrusher: Configuration."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-smart-crusher.md
  - by-subject/headroom/docs/headroom-docs-content-docs-smart-crusher-2.md
---

# SmartCrusher

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/smart-crusher.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use SmartCrusher: Configuration.

## Configuration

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

## Configuration Options

| Option | Default | Description |
|---|---|---|
| min_tokens_to_crush | 200 | Only compress arrays with more than this many tokens |
| min_items_to_analyze | 5 | Minimum items before analyzing for compression |
| max_items_after_crush | 15 | Maximum items to keep after compression |
| variance_threshold | 2.0 | Statistical variance threshold for analysis |
| uniqueness_threshold | 0.1 | Uniqueness threshold for deduplication |
| similarity_threshold | 0.8 | Similarity threshold for grouping |
| preserve_change_points | True | Preserve significant transitions in data |
| first_fraction | 0.3 | Fraction of items always kept from the start |
| last_fraction | 0.15 | Fraction of items always kept from the end |
| dedup_identical_items | True | Deduplicate identical items |
| use_feedback_hints | True | Use TOIN feedback hints for scoring |

## Example: Before and After

Consider a tool that returns 1,000 search results:

```python
# Before compression: 45,000 tokens
{
    "results": [
        {"id": 1, "status": "ok", "message": "Success", "timestamp": "..."},
        {"id": 2, "status": "ok", "message": "Success", "timestamp": "..."},
        # ... 995 more "ok" results ...
        {"id": 998, "status": "error", "message": "Connection timeout", "timestamp": "..."},
        {"id": 999, "status": "ok", "message": "Success", "timestamp": "..."},
        {"id": 1000, "status": "ok", "message": "Success", "timestamp": "..."},
    ]
}

# After SmartCrusher's lossy keep/drop path (with_compaction=False):
# ~15-16 items kept -- first items, last items, and the error at id=998
```

The LLM sees the structure, the error, and a representative sample -- everything it needs to answer "find errors in the last 24 hours" without wading through 1,000 identical success responses. Note this specific shape (mostly-identical items, one error) is also exactly what the lossless table fold favors (see the callout above), so with default settings this array is more likely to be re-encoded compactly with every item still present than reduced to ~15 items -- the numbers above illustrate the scored keep/drop path, not a guarantee of which path a given array takes.

Automatic routing

  You don't need to call SmartCrusher directly. The ContentRouter detects JSON arrays and routes them to SmartCrusher automatically. Direct usage is available when you want fine-grained control over the configuration.
