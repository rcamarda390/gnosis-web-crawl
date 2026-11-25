---
title: "Reversible Compression (CCR)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Reversible Compression (CCR)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-ccr-2.md
---

# Reversible Compression (CCR)

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Reversible Compression (CCR).

Headroom's CCR (Compress-Cache-Retrieve) architecture makes compression reversible. When content is compressed, the original data is cached locally. If the LLM needs the full data, it retrieves it instantly.

Nothing is ever thrown away

  Unlike traditional lossy compression, CCR guarantees that every piece of original data remains accessible in the compression store, even when the compressed content the LLM sees is much smaller. Actual token savings depend heavily on how redundant the source data is -- see [How Compression Works](https://github.com/docs/how-compression-works#content-type-detection) for measured ranges per content type.

## The problem with traditional compression

Traditional compression forces a difficult tradeoff:

- Aggressive compression risks losing data the LLM needs
- Conservative compression misses out on token savings

CCR eliminates this tradeoff entirely. Compress aggressively, retrieve on demand.

## Architecture

CCR flows through four phases:

```
TOOL OUTPUT (1000 items)
  -> SmartCrusher compresses to 20 items
  -> Original cached with hash=abc123
  -> Retrieval tool injected into context

LLM PROCESSING
  Option A: LLM solves task with 20 items -> Done (90% savings)
  Option B: LLM calls headroom_retrieve(hash=abc123)
            -> Response Handler returns full data automatically
```

## Phase 1: Compression Store

When SmartCrusher compresses tool output:

1. The original content is stored, keyed by hash, with LRU-style eviction once the store hits capacity. In the proxy, this store defaults to a SQLite file (ccr_store.db in the workspace directory) rather than a pure in-process dict -- so it survives a proxy restart and is shared across worker processes. Set HEADROOM_CCR_BACKEND=memory to opt back into an in-process-only store. Other backend names are resolved via the headroom.ccr_backend setuptools entry-point group (e.g. a redis backend, if one is installed and registered) -- none besides sqlite/memory ship in this repo. See headroom/cache/compression_store.py:1000-1017.
2. A hash key is generated for retrieval
3. A marker is added to the compressed output:

```
[1000 items compressed to 20. Retrieve more: hash=abc123]
```

## Phase 2: Tool Injection

Headroom injects a headroom_retrieve tool into the LLM's available tools:

```json
{
  "name": "headroom_retrieve",
  "description": "Retrieve original uncompressed data from Headroom cache",
  "parameters": {
    "hash": "The hash key from the compression marker"
  }
}
```

The LLM sees this tool alongside your application's tools and can call it whenever the compressed data is insufficient.

If your client already registers retrieval through MCP, Headroom keeps that
client-owned tool instead of adding a second bare headroom_retrieve.
Supported spellings include OpenCode's headroom_headroom_retrieve and MCP
wrappers such as mcp__headroom__headroom_retrieve and
mcp_Headroom_headroom_retrieve. The same rule applies to session-aware
injection and the per-request fallback, so Headroom does not advertise an
unavailable bare retrieval tool alongside the client's executable alias.

These ownership aliases are limited to the default headroom MCP server
name. An unrelated server such as mcp__other__headroom_retrieve does not
replace the proxy's retrieval tool. Optional CCR system instructions use
the executable name selected from the available tool definitions.
