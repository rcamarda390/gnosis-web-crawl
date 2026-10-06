---
title: "Reversible Compression (CCR): Phase 4: Context Tracker"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Reversible Compression (CCR): Phase 4: Context Tracker."
relates_to: ["headroom-docs-content-docs-ccr", "headroom-docs-content-docs-ccr-3"]
---

# Reversible Compression (CCR)

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Reversible Compression (CCR): Phase 4: Context Tracker.

## Phase 4: Context Tracker

Across multiple turns, the Context Tracker maintains awareness of all compressed content:

1. Remembers what was compressed in earlier turns
2. Analyzes new queries for relevance to compressed content
3. Proactively expands relevant data before the LLM asks

```
Turn 1: User searches for files
        -> 500 files compressed to 15, cached (hash=abc123)
        -> LLM answers with 15 files

Turn 5: User asks "What about the auth middleware?"
        -> Context Tracker detects "auth" may match cached content
        -> Proactively expands compressed data
        -> LLM finds auth_middleware.py in the full list
```

## Retrieving originals

CCR works automatically on the Anthropic and OpenAI proxy paths, but you can also retrieve cached data programmatically:

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
```ts twoslash
import { compress } from "headroom-ai";
import type { CCRConfig } from "headroom-ai";

// CCR is enabled by default when compressing through the proxy.
const result = await compress(messages, {
  model: "gpt-4o",
});

// Access compressed messages — CCR markers are embedded automatically
console.log(result.messages);

// CCR configuration options
const ccrConfig: CCRConfig = {
  enabled: true,
  injectTool: true,             // Inject headroom_retrieve tool
  injectRetrievalMarker: true,  // Add retrieval markers to compressed output
  feedbackEnabled: true,        // Learn from retrieval patterns
  storeMaxEntries: 1000,        // Max cached items
  storeTtlSeconds: 3600,        // Cache TTL
};
```
</Tab>
<Tab value="Python">
The full CCR loop -- markers injected, `headroom_retrieve` tool added to the
request, and the model's retrieval call resolved automatically -- only runs
through `headroom proxy` (`headroom/proxy/handlers/*.py` wire tool injection
and the response handler; the direct SDK client does not). Point an OpenAI
client at the proxy to get it:

```python
from openai import OpenAI

# Start `headroom proxy` first (defaults to port 8787); use --no-optimize
# for a passthrough baseline or --no-ccr to disable CCR specifically.
client = OpenAI(base_url="http://127.0.0.1:8787/v1", api_key="local")

response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
)
```

## Retrieving originals (cont. 1)

`HeadroomClient` (the direct SDK integration, no proxy) still routes JSON
tool outputs through SmartCrusher and embeds `<<ccr:HASH>>` markers when a
compression ratio warrants one, and the original is stored and retrievable
via `headroom.cache.compression_store`. It does **not**, however, inject the
`headroom_retrieve` tool or intercept the model's retrieval call for you --
that wiring lives only in the proxy's request handlers. Resolve markers
yourself with `headroom.ccr.marker_resolution.resolve_markers_in_text` if
you're integrating CCR outside the proxy.
</Tab>
</Tabs>

## Retention

Proxy CCR originals are kept for 1800 seconds (30 minutes) by default. For longer autonomous
agent runs, set `HEADROOM_CCR_TTL_SECONDS` before starting the proxy:

```bash
HEADROOM_CCR_TTL_SECONDS=7200 headroom proxy
```

Check the effective setting at `/v1/retrieve/stats` under
`store.default_ttl_seconds`.

## Message-level CCR

> **Retired:** The "Message-level CCR via IntelligentContext" feature (where `IntelligentContext` would store dropped messages in CCR with a retrieval marker) was part of the `IntelligentContextConfig` API that has since been removed. Context management is now handled automatically by the pipeline without a separate configurable IntelligentContext stage. Tool-output CCR via SmartCrusher and ContentRouter remains fully supported.

## CCR-enabled components

| Component | What it compresses | CCR integration |
|---|---|---|
| **SmartCrusher** | JSON arrays (tool outputs) | Stores original array, marker includes hash |
| **ContentRouter** | Code, logs, search results, text | Stores original content by strategy |
