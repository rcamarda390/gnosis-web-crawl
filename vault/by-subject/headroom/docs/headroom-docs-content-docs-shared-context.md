---
title: "SharedContext"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/shared-context.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use SharedContext."
relates_to: ["headroom-docs-content-docs-shared-context-2"]
---

# SharedContext

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/shared-context.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use SharedContext.

When agents hand off to each other, context gets replayed in full. SharedContext compresses what moves between agents using Headroom's compression pipeline, typically saving **~80% of tokens** on agent handoffs.

## Quick Start

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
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
</Tab>
<Tab value="Python">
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
</Tab>
</Tabs>

## `put(key, content, agent?)`

Store content under a key. Compresses automatically using Headroom's full pipeline (SmartCrusher for JSON, CodeCompressor for code, Kompress for text).

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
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
</Tab>
<Tab value="Python">
```python
entry = ctx.put("findings", big_json_output, agent="researcher")

entry.original_tokens     # 20,000
entry.compressed_tokens   # 4,000
entry.savings_percent     # 80.0
entry.transforms          # ["router:json:0.20"]
```
</Tab>
</Tabs>

## `get(key, full?)`

Retrieve content. Returns the compressed version by default, or the original with `full=True`.

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
```ts twoslash
import { SharedContext } from "headroom-ai";
const ctx = new SharedContext();
// ---cut---
const compressed = ctx.get("findings");                  // 4K tokens
const original = ctx.get("findings", { full: true });    // 20K tokens
const missing = ctx.get("nonexistent");                  // null
```
</Tab>
<Tab value="Python">
```python
compressed = ctx.get("findings")              # 4K tokens
original = ctx.get("findings", full=True)     # 20K tokens
missing = ctx.get("nonexistent")              # None
```
</Tab>
</Tabs>

## `stats()`

Aggregated statistics across all entries.

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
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
</Tab>
<Tab value="Python">
```python
stats = ctx.stats()
stats.entries                  # 3
stats.total_original_tokens    # 60000
stats.total_compressed_tokens  # 12000
stats.total_tokens_saved       # 48000
stats.savings_percent          # 80.0
```
</Tab>
</Tabs>

## `keys()` and `clear()`

`keys()` lists all non-expired keys. `clear()` removes all entries.
