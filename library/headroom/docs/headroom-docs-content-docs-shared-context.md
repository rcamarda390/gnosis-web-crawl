---
title: "SharedContext"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/shared-context.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use SharedContext."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-shared-context-2.md
---

# SharedContext

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/shared-context.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use SharedContext.

When agents hand off to each other, context gets replayed in full. SharedContext compresses what moves between agents using Headroom's compression pipeline, typically saving ~80% of tokens on agent handoffs.

## Quick Start

```ts twoslash
import { SharedContext } from "headroom-ai";

const ctx = new SharedContext();

// Agent A stores large output
const entry = await ctx.put("research", bigResearchOutput, {
  agent: "researcher",
});

// Agent B gets compressed version (~80% smaller)
const summary = ctx.get("research");

// Agent B needs full details on demand
const full = ctx.get("research", { full: true });
```
```python
from headroom import SharedContext

ctx = SharedContext()

# Agent A stores large output
ctx.put("research", big_research_output, agent="researcher")

# Agent B gets compressed version (~80% smaller)
summary = ctx.get("research")

# Agent B needs full details on demand
full = ctx.get("research", full=True)
```

## put(key, content, agent?)

Store content under a key. Compresses automatically using Headroom's full pipeline (SmartCrusher for JSON, CodeCompressor for code, Kompress for text).

```ts twoslash
import { SharedContext } from "headroom-ai";
const ctx = new SharedContext();
// ---cut---
const entry = await ctx.put("findings", bigJsonOutput, {
  agent: "researcher",
});

entry.originalTokens;   // 20000
entry.compressedTokens;  // 4000
entry.savingsPercent;    // 80.0
entry.transforms;        // ["router:json:0.20"]
```
```python
entry = ctx.put("findings", big_json_output, agent="researcher")

entry.original_tokens     # 20,000
entry.compressed_tokens   # 4,000
entry.savings_percent     # 80.0
entry.transforms          # ["router:json:0.20"]
```

## get(key, full?)

Retrieve content. Returns the compressed version by default, or the original with full=True.

```ts twoslash
import { SharedContext } from "headroom-ai";
const ctx = new SharedContext();
// ---cut---
const compressed = ctx.get("findings");                  // 4K tokens
const original = ctx.get("findings", { full: true });    // 20K tokens
const missing = ctx.get("nonexistent");                  // null
```
```python
compressed = ctx.get("findings")              # 4K tokens
original = ctx.get("findings", full=True)     # 20K tokens
missing = ctx.get("nonexistent")              # None
```

## stats()

Aggregated statistics across all entries.

```ts twoslash
import { SharedContext } from "headroom-ai";
const ctx = new SharedContext();
// ---cut---
const stats = ctx.stats();
stats.entries;                // 3
stats.totalOriginalTokens;    // 60000
stats.totalCompressedTokens;  // 12000
stats.totalTokensSaved;       // 48000
stats.savingsPercent;         // 80.0
```
```python
stats = ctx.stats()
stats.entries                  # 3
stats.total_original_tokens    # 60000
stats.total_compressed_tokens  # 12000
stats.total_tokens_saved       # 48000
stats.savings_percent          # 80.0
```

## keys() and clear()

keys() lists all non-expired keys. clear() removes all entries.

## Configuration

```ts twoslash
import { SharedContext } from "headroom-ai";
// ---cut---
const ctx = new SharedContext({
  model: "claude-sonnet-4-5-20250929",  // For token counting
  ttl: 3600,                             // 1 hour (default)
  maxEntries: 100,                       // Evicts oldest when full
});
```
```python
ctx = SharedContext(
    model="claude-sonnet-4-5-20250929",  # For token counting
    ttl=3600,                             # 1 hour (default)
    max_entries=100,                       # Evicts oldest when full
)
```

Entries expire after ttl seconds. When maxEntries is reached, the oldest entry is evicted.
